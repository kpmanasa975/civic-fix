import base64
from io import BytesIO
import os
import sqlite3
import tempfile
import unittest
from unittest.mock import patch


_test_directory = tempfile.TemporaryDirectory(prefix='civic-fix-tests-')
os.environ['APP_ENV'] = 'development'
os.environ.pop('ADMIN_EMAIL', None)
os.environ.pop('ADMIN_PASSWORD', None)
os.environ['JANASEVA_DB_PATH'] = os.path.join(_test_directory.name, 'test.sqlite3')
os.environ['JANASEVA_UPLOAD_DIR'] = os.path.join(_test_directory.name, 'uploads')

import app as civic_app
from werkzeug.datastructures import FileStorage
from werkzeug.security import generate_password_hash


civic_app.init()
civic_app.app.config.update(TESTING=True)


class CivicFixTests(unittest.TestCase):
    def setUp(self):
        connection = civic_app.db()
        connection.execute('DELETE FROM community_comments')
        connection.execute('DELETE FROM community_likes')
        connection.execute('DELETE FROM community_posts')
        connection.execute('DELETE FROM complaint_history')
        connection.execute('DELETE FROM notifications')
        connection.execute('DELETE FROM complaints')
        connection.execute("DELETE FROM users WHERE role='citizen'")
        cursor = connection.execute(
            'INSERT INTO users(name,email,password,role,district,taluk,village) VALUES(?,?,?,?,?,?,?)',
            ('Test Citizen', 'citizen@example.test', generate_password_hash('citizen-pass'), 'citizen', 'Bagalkot', 'Bagalkot', 'Demo Village')
        )
        self.citizen_id = cursor.lastrowid
        connection.commit()
        connection.close()
        self.client = civic_app.app.test_client()
        with self.client.session_transaction() as session:
            session['uid'] = self.citizen_id

    def create_payload(self, **overrides):
        payload = {
            'title': 'Pothole on Main Road',
            'description': 'A deep pothole on the road is causing danger to vehicles.',
            'category': 'Road',
            'district': 'Bagalkot',
            'taluk': 'Bagalkot',
            'village': 'Demo Village',
            'client_token': 'test-token-1',
            'source': 'web',
        }
        payload.update(overrides)
        return payload

    def test_api_creation_is_idempotent_and_groups_similar_reports(self):
        first = self.client.post('/api/complaints', data=self.create_payload())
        self.assertEqual(first.status_code, 201)
        first_result = first.get_json()
        self.assertTrue(first_result['created'])
        self.assertTrue(first_result['reference'].startswith('CF-'))

        retry = self.client.post('/api/complaints', data=self.create_payload())
        self.assertEqual(retry.status_code, 200)
        self.assertFalse(retry.get_json()['created'])
        self.assertEqual(retry.get_json()['id'], first_result['id'])

        similar = self.client.post('/api/complaints', data=self.create_payload(
            client_token='test-token-2',
            title='Pothole on Main Road',
            description='A deep pothole on the road is causing danger to vehicles.',
        ))
        self.assertEqual(similar.status_code, 201)
        self.assertEqual(similar.get_json()['duplicate_of'], first_result['id'])

        connection = civic_app.db()
        total = connection.execute('SELECT COUNT(*) AS count FROM complaints').fetchone()['count']
        actions = [row['action'] for row in connection.execute(
            'SELECT action FROM complaint_history WHERE complaint_id=? ORDER BY id',
            (similar.get_json()['id'],)
        ).fetchall()]
        connection.close()
        self.assertEqual(total, 2)
        self.assertIn('grouped', actions)

    def test_reverse_geocode_requires_coordinates_and_returns_area_data(self):
        invalid = self.client.get('/api/reverse-geocode?latitude=bad&longitude=10')
        self.assertEqual(invalid.status_code, 400)

        class AddressResponse:
            def __enter__(self):
                return self
            def __exit__(self, *args):
                return False
            def read(self):
                return base64.b64decode(
                    base64.b64encode(
                        b'{"display_name":"Main Road, Bagalkot Town, Bagalkot, Karnataka, India","address":{"village":"Bagalkot Town","county":"Bagalkot","state_district":"Bagalkot","state":"Karnataka"}}'
                    )
                )

        with patch.object(civic_app.urllib.request, 'urlopen', return_value=AddressResponse()):
            result = self.client.get('/api/reverse-geocode?latitude=16.169&longitude=75.655')
        self.assertEqual(result.status_code, 200)
        payload = result.get_json()
        self.assertEqual(payload['district'], 'Bagalkot')
        self.assertEqual(payload['taluk'], 'Bagalkot')
        self.assertEqual(payload['village'], 'Bagalkot Town')
        self.assertTrue(payload['address'])

    def test_api_rejects_invalid_locations_and_coordinate_ranges(self):
        invalid_location = self.client.post('/api/complaints', data=self.create_payload(
            client_token='invalid-location',
            taluk='Not a real taluk',
        ))
        self.assertEqual(invalid_location.status_code, 400)

        invalid_coordinates = self.client.post('/api/complaints', data=self.create_payload(
            client_token='invalid-coordinates',
            latitude='95',
            longitude='181',
        ))
        self.assertEqual(invalid_coordinates.status_code, 400)

    def test_registration_and_main_pages_render(self):
        public_client = civic_app.app.test_client()
        self.assertEqual(public_client.get('/').status_code, 200)
        self.assertEqual(public_client.get('/about').status_code, 200)
        self.assertEqual(public_client.get('/voice').status_code, 200)

        invalid_registration = public_client.post('/register', data={
            'name': 'New Citizen',
            'email': 'new@example.test',
            'password': 'long-enough',
            'district': 'Bagalkot',
            'taluk': 'Not a taluk',
            'village': 'Sample village',
        })
        self.assertEqual(invalid_registration.status_code, 200)

        registration = public_client.post('/register', data={
            'name': 'New Citizen',
            'email': 'new@example.test',
            'password': 'long-enough',
            'district': 'Bagalkot',
            'taluk': 'Bagalkot',
            'panchayat': 'Demo Panchayat',
            'village': 'Sample village',
        })
        self.assertEqual(registration.status_code, 302)
        self.assertEqual(self.client.get('/').status_code, 200)
        self.assertEqual(self.client.get('/complaint').status_code, 200)

    def test_tracking_is_scoped_to_the_reporting_citizen(self):
        created = self.client.post('/api/complaints', data=self.create_payload()).get_json()
        response = self.client.get('/api/complaints/track?reference=' + created['reference'])
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.get_json()['history'])
        self.assertEqual(self.client.get('/complaint/{}'.format(created['id'])).status_code, 200)

        connection = civic_app.db()
        cursor = connection.execute(
            'INSERT INTO users(name,email,password,role) VALUES(?,?,?,?)',
            ('Other Citizen', 'other@example.test', generate_password_hash('other-pass'), 'citizen')
        )
        other_id = cursor.lastrowid
        connection.commit()
        connection.close()
        other_client = civic_app.app.test_client()
        with other_client.session_transaction() as session:
            session['uid'] = other_id
        denied = other_client.get('/api/complaints/track?reference=' + created['reference'])
        self.assertEqual(denied.status_code, 404)

    def test_admin_assignment_and_worker_status_are_recorded(self):
        created = self.client.post('/api/complaints', data=self.create_payload()).get_json()
        connection = civic_app.db()
        admin_id = connection.execute("SELECT id FROM users WHERE role='admin' LIMIT 1").fetchone()['id']
        worker_id = connection.execute("SELECT id FROM users WHERE role='worker' AND category='Road' LIMIT 1").fetchone()['id']
        connection.close()

        admin_client = civic_app.app.test_client()
        with admin_client.session_transaction() as session:
            session['uid'] = admin_id
        assigned = admin_client.post(
            '/admin/complaints/{}/assign'.format(created['id']),
            data={'worker_id': str(worker_id)}
        )
        self.assertEqual(assigned.status_code, 302)

        worker_client = civic_app.app.test_client()
        with worker_client.session_transaction() as session:
            session['uid'] = worker_id
        updated = worker_client.post(
            '/staff/complaints/{}/status'.format(created['id']),
            data={'status': 'In Progress', 'remarks': 'Inspection started.'}
        )
        self.assertEqual(updated.status_code, 302)
        connection = civic_app.db()
        complaint = connection.execute('SELECT status,worker_id FROM complaints WHERE id=?', (created['id'],)).fetchone()
        actions = [row['action'] for row in connection.execute(
            'SELECT action FROM complaint_history WHERE complaint_id=? ORDER BY id',
            (created['id'],)
        ).fetchall()]
        connection.close()
        self.assertEqual(complaint['status'], 'In Progress')
        self.assertEqual(complaint['worker_id'], worker_id)
        self.assertIn('assigned', actions)
        self.assertIn('status_updated', actions)

    def test_worker_after_photo_is_persisted_and_visible_to_citizen(self):
        image_bytes = base64.b64decode(
            'iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+/l2cAAAAASUVORK5CYII='
        )
        payload = self.create_payload(client_token='worker-after-photo')
        payload['photo'] = (BytesIO(image_bytes), 'original.png')
        created = self.client.post(
            '/api/complaints',
            data=payload,
            content_type='multipart/form-data',
        ).get_json()
        connection = civic_app.db()
        worker_id = connection.execute(
            'SELECT worker_id FROM complaints WHERE id=?', (created['id'],)
        ).fetchone()['worker_id']
        connection.close()

        worker_client = civic_app.app.test_client()
        with worker_client.session_transaction() as session:
            session['uid'] = worker_id

        with patch.object(civic_app, 'verify_after_photo', return_value=(True, 'Verified.')):
            response = worker_client.post(
                '/worker/{}/complete'.format(created['id']),
                data={
                    'before_img': (BytesIO(image_bytes), 'before.png'),
                    'after_img': (BytesIO(image_bytes), 'after.png'),
                    'remarks': 'The pothole was repaired.',
                    'photo_confirm': 'yes',
                },
                content_type='multipart/form-data',
                headers={
                    'Accept': 'application/json',
                    'X-Requested-With': 'XMLHttpRequest',
                },
            )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()['redirect_url'], '/complaint/{}'.format(created['id']))

        connection = civic_app.db()
        complaint = connection.execute(
            'SELECT citizen_img,before_img,after_img,status,resolution_remarks FROM complaints WHERE id=?',
            (created['id'],)
        ).fetchone()
        connection.close()
        self.assertEqual(complaint['status'], 'Resolved - Awaiting Citizen')
        self.assertEqual(complaint['resolution_remarks'], 'The pothole was repaired.')
        self.assertTrue(complaint['citizen_img'])
        self.assertTrue(complaint['before_img'])
        self.assertTrue(complaint['after_img'])

        citizen_detail = self.client.get('/complaint/{}'.format(created['id']))
        self.assertIn(b'Original complaint photo', citizen_detail.data)
        self.assertIn(b'Before work', citizen_detail.data)
        self.assertIn(b'After work', citizen_detail.data)
        self.assertIn(b'The pothole was repaired.', citizen_detail.data)
        self.assertIn(b'Work completed', citizen_detail.data)
        self.assertIn(('/uploads/' + complaint['after_img']).encode(), citizen_detail.data)
        for image_name in (complaint['citizen_img'], complaint['before_img'], complaint['after_img']):
            image_response = self.client.get('/uploads/' + image_name)
            self.assertEqual(image_response.status_code, 200)
            self.assertEqual(image_response.data, image_bytes)
            image_response.close()

        anonymous = civic_app.app.test_client()
        self.assertEqual(
            anonymous.get('/uploads/' + complaint['after_img']).status_code,
            302
        )

        connection = civic_app.db()
        other_id = connection.execute(
            'INSERT INTO users(name,email,password,role) VALUES(?,?,?,?)',
            ('Other Citizen', 'photo-other@example.test', generate_password_hash('other-pass'), 'citizen')
        ).lastrowid
        connection.commit()
        connection.close()
        other_client = civic_app.app.test_client()
        with other_client.session_transaction() as session:
            session['uid'] = other_id
        self.assertEqual(
            other_client.get('/uploads/' + complaint['after_img']).status_code,
            403
        )

        civic_app.init()
        persisted_image = self.client.get('/uploads/' + complaint['after_img'])
        self.assertEqual(persisted_image.status_code, 200)
        self.assertEqual(persisted_image.data, image_bytes)
        persisted_image.close()

    def test_worker_can_complete_with_after_photo_without_reuploading_before_photo(self):
        image_bytes = base64.b64decode(
            'iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+/l2cAAAAASUVORK5CYII='
        )
        payload = self.create_payload(client_token='worker-after-only')
        payload['photo'] = (BytesIO(image_bytes), 'original.png')
        created = self.client.post(
            '/api/complaints',
            data=payload,
            content_type='multipart/form-data',
        ).get_json()
        connection = civic_app.db()
        worker_id = connection.execute(
            'SELECT worker_id FROM complaints WHERE id=?', (created['id'],)
        ).fetchone()['worker_id']
        connection.close()
        worker_client = civic_app.app.test_client()
        with worker_client.session_transaction() as session:
            session['uid'] = worker_id

        with patch.object(civic_app, 'verify_after_photo', return_value=(True, 'Verified.')):
            response = worker_client.post(
                '/worker/{}/complete'.format(created['id']),
                data={
                    'after_img': (BytesIO(image_bytes), 'after-only.png'),
                    'remarks': 'Repair completed.',
                    'photo_confirm': 'yes',
                },
                content_type='multipart/form-data',
            )
        self.assertEqual(response.status_code, 302)
        connection = civic_app.db()
        complaint = connection.execute(
            'SELECT citizen_img,before_img,after_img,status FROM complaints WHERE id=?',
            (created['id'],)
        ).fetchone()
        connection.close()
        self.assertIsNone(complaint['before_img'])
        self.assertTrue(complaint['citizen_img'])
        self.assertEqual(complaint['status'], 'Resolved - Awaiting Citizen')
        self.assertTrue(complaint['after_img'])
        citizen_detail = self.client.get('/complaint/{}'.format(created['id']))
        self.assertIn(b'After work', citizen_detail.data)
        image_response = self.client.get('/uploads/' + complaint['after_img'])
        self.assertEqual(image_response.data, image_bytes)
        image_response.close()

    def test_completion_photo_validation_checks_formats_content_and_size(self):
        examples = (
            ('work.jpg', 'image/jpeg', b'\xff\xd8\xffdata'),
            ('work.jpeg', 'image/jpeg', b'\xff\xd8\xffdata'),
            ('work.png', 'image/png', b'\x89PNG\r\n\x1a\ndata'),
            ('work.webp', 'image/webp', b'RIFFxxxxWEBPdata'),
        )
        for filename, mimetype, content in examples:
            with self.subTest(filename=filename):
                upload = FileStorage(
                    stream=BytesIO(content),
                    filename=filename,
                    content_type=mimetype,
                )
                size, extension = civic_app.inspect_completion_image(upload)
                self.assertEqual(size, len(content))
                self.assertEqual(extension, os.path.splitext(filename)[1])

        mismatched = FileStorage(
            stream=BytesIO(b'\xff\xd8\xffdata'),
            filename='misnamed.png',
            content_type='image/png',
        )
        with self.assertRaisesRegex(ValueError, 'contents do not match'):
            civic_app.inspect_completion_image(mismatched)

        oversized = FileStorage(
            stream=BytesIO(b'\x89PNG\r\n\x1a\n' + b'x' * (5 * 1024 * 1024)),
            filename='large.png',
            content_type='image/png',
        )
        with self.assertRaisesRegex(ValueError, '5 MB or smaller'):
            civic_app.inspect_completion_image(oversized)

    def test_migration_adds_round_two_columns_without_losing_existing_rows(self):
        legacy_path = os.path.join(_test_directory.name, 'legacy.sqlite3')
        legacy = sqlite3.connect(legacy_path)
        legacy.executescript(
            'CREATE TABLE users(id INTEGER PRIMARY KEY);'
            'INSERT INTO users(id) VALUES(7);'
            'CREATE TABLE complaints(id INTEGER PRIMARY KEY,title TEXT);'
            "INSERT INTO complaints(id,title) VALUES(23,'Existing complaint');"
            'CREATE TABLE notifications(id INTEGER PRIMARY KEY,user_id INTEGER,complaint_id INTEGER,message TEXT,created TEXT,seen INTEGER DEFAULT 0);'
            "INSERT INTO notifications(id,user_id,message,created,seen) VALUES(31,7,'Existing update','2025-01-01',0);"
        )
        legacy.commit()
        legacy.close()

        original_path = civic_app.DB
        try:
            civic_app.DB = legacy_path
            civic_app.init()
        finally:
            civic_app.DB = original_path

        connection = sqlite3.connect(legacy_path)
        row = connection.execute('SELECT id,title,priority,client_token FROM complaints WHERE id=23').fetchone()
        notification = connection.execute(
            'SELECT id,message,seen,category,related_url FROM notifications WHERE id=31'
        ).fetchone()
        user_active = connection.execute('SELECT active FROM users WHERE id=7').fetchone()[0]
        connection.close()
        self.assertEqual(row[0:2], (23, 'Existing complaint'))
        self.assertEqual(row[2], 'Low')
        self.assertIsNone(row[3])
        self.assertEqual(notification[:3], (31, 'Existing update', 0))
        self.assertEqual(notification[3:], ('complaint', ''))
        self.assertEqual(user_active, 1)

    def test_community_posts_are_role_protected_and_likes_toggle(self):
        forbidden = self.client.post('/community/posts', data={
            'description': 'Road repair completed in the village.',
            'district': 'Bagalkot',
            'taluk': 'Bagalkot',
            'village': 'Demo Village',
        })
        self.assertEqual(forbidden.status_code, 403)

        connection = civic_app.db()
        worker_id = connection.execute(
            "SELECT id FROM users WHERE role='worker' AND category='Road' LIMIT 1"
        ).fetchone()['id']
        connection.close()
        worker_client = civic_app.app.test_client()
        with worker_client.session_transaction() as session:
            session['uid'] = worker_id

        created = worker_client.post('/community/posts', data={
            'description': 'Road repair completed in the village.',
            'district': 'Bagalkot',
            'taluk': 'Bagalkot',
            'village': 'Demo Village',
        })
        self.assertEqual(created.status_code, 201)
        post_id = created.get_json()['id']
        self.assertEqual(self.client.get('/community').status_code, 200)

        first_like = self.client.post('/community/posts/{}/like'.format(post_id))
        self.assertEqual(first_like.get_json(), {'liked': True, 'count': 1})
        second_like = self.client.post('/community/posts/{}/like'.format(post_id))
        self.assertEqual(second_like.get_json(), {'liked': False, 'count': 0})

        comment = self.client.post('/community/posts/{}/comments'.format(post_id), data={
            'body': 'Thank you for the update.'
        })
        self.assertEqual(comment.status_code, 201)
        self.assertEqual(comment.get_json()['body'], 'Thank you for the update.')
        feed = self.client.get('/community')
        self.assertIn(b'Road repair completed in the village.', feed.data)
        self.assertIn(b'Thank you for the update.', feed.data)
        filtered = self.client.get('/community?district=Bagalkot&taluk=Bagalkot')
        self.assertIn(b'Road repair completed in the village.', filtered.data)
        excluded = self.client.get('/community?district=Bagalkot&taluk=Badami')
        self.assertNotIn(b'Road repair completed in the village.', excluded.data)
        self.assertEqual(self.client.get('/community?district=Invalid').status_code, 400)

    def test_notifications_are_owner_scoped_and_submission_is_notified(self):
        created = self.client.post('/api/complaints', data=self.create_payload())
        self.assertEqual(created.status_code, 201)
        connection = civic_app.db()
        notification = connection.execute(
            "SELECT id,category,seen FROM notifications WHERE user_id=? AND category='submission' "
            'ORDER BY id DESC LIMIT 1',
            (self.citizen_id,)
        ).fetchone()
        other_id = connection.execute(
            'INSERT INTO users(name,email,password,role) VALUES(?,?,?,?)',
            ('Other Citizen', 'notifications@example.test', generate_password_hash('other-pass'), 'citizen')
        ).lastrowid
        connection.commit()
        connection.close()
        self.assertIsNotNone(notification)
        self.assertEqual(notification['seen'], 0)

        other_client = civic_app.app.test_client()
        with other_client.session_transaction() as session:
            session['uid'] = other_id
        self.assertEqual(
            other_client.post('/notifications/{}/read'.format(notification['id'])).status_code,
            404
        )
        self.assertEqual(self.client.get('/notifications').status_code, 200)
        self.client.post('/notifications/read-all')
        connection = civic_app.db()
        seen = connection.execute(
            'SELECT seen FROM notifications WHERE id=? AND user_id=?',
            (notification['id'], self.citizen_id)
        ).fetchone()['seen']
        connection.close()
        self.assertEqual(seen, 1)

    def test_role_dashboards_category_management_and_admin_export(self):
        connection = civic_app.db()
        admin_id = connection.execute(
            "SELECT id FROM users WHERE role='admin' LIMIT 1"
        ).fetchone()['id']
        connection.close()
        admin_client = civic_app.app.test_client()
        with admin_client.session_transaction() as session:
            session['uid'] = admin_id

        dashboard = admin_client.get('/')
        self.assertEqual(dashboard.status_code, 200)
        self.assertIn(b'Manage categories', dashboard.data)
        self.assertIn(b'Manage citizens', dashboard.data)
        report = admin_client.get('/admin/reports.csv')
        self.assertEqual(report.status_code, 200)
        self.assertIn(b'Category,Department,Total', report.data)
        self.assertEqual(self.client.get('/admin/reports.csv').status_code, 403)
        self.assertEqual(self.client.post('/admin/notifications', data={
            'audience': 'citizens',
            'message': 'Road maintenance planned this week.',
        }).status_code, 403)
        announcement = admin_client.post('/admin/notifications', data={
            'audience': 'citizens',
            'message': 'Road maintenance planned this week.',
        })
        self.assertEqual(announcement.status_code, 302)
        citizen_notifications = self.client.get('/api/notifications').get_json()['notifications']
        self.assertTrue(any(
            item['category'] == 'announcement'
            and item['message'] == 'Road maintenance planned this week.'
            for item in citizen_notifications
        ))

        created = admin_client.post('/admin/categories', data={
            'name': 'Community Parks',
            'department': 'Parks Services',
            'worker_category': 'Parks',
        })
        self.assertEqual(created.status_code, 302)
        self.assertIn('Community Parks', civic_app.category_options())
        updated = admin_client.post(
            '/admin/categories/Community Parks/department',
            data={'department': 'Green Spaces'},
        )
        self.assertEqual(updated.status_code, 302)
        self.assertEqual(civic_app.category_routing('Community Parks'), ('Green Spaces', 'Parks'))
        retired = admin_client.post('/admin/categories/Community Parks/retire')
        self.assertEqual(retired.status_code, 302)
        self.assertNotIn('Community Parks', civic_app.category_options())

        retired_road = admin_client.post('/admin/categories/Road/retire')
        self.assertEqual(retired_road.status_code, 302)
        report = self.client.post('/api/complaints', data=self.create_payload(
            client_token='retired-road-category',
            category='Road',
        ))
        self.assertEqual(report.status_code, 201)
        connection = civic_app.db()
        category = connection.execute(
            'SELECT category FROM complaints WHERE id=?',
            (report.get_json()['id'],)
        ).fetchone()['category']
        connection.execute(
            "UPDATE complaint_categories SET active=1 WHERE name='Road'"
        )
        connection.commit()
        connection.close()
        self.assertEqual(category, 'Other')

    def test_disabling_citizen_blocks_access_without_deleting_complaints(self):
        created = self.client.post('/api/complaints', data=self.create_payload()).get_json()
        connection = civic_app.db()
        admin_id = connection.execute(
            "SELECT id FROM users WHERE role='admin' LIMIT 1"
        ).fetchone()['id']
        connection.close()
        admin_client = civic_app.app.test_client()
        with admin_client.session_transaction() as session:
            session['uid'] = admin_id

        response = admin_client.post('/admin/citizens/{}/toggle'.format(self.citizen_id))
        self.assertEqual(response.status_code, 302)
        self.assertEqual(self.client.get('/community').status_code, 302)
        connection = civic_app.db()
        complaint = connection.execute(
            'SELECT id FROM complaints WHERE id=? AND citizen_id=?',
            (created['id'], self.citizen_id)
        ).fetchone()
        active = connection.execute(
            'SELECT active FROM users WHERE id=?',
            (self.citizen_id,)
        ).fetchone()['active']
        connection.close()
        self.assertIsNotNone(complaint)
        self.assertEqual(active, 0)

    def test_voice_summary_apis_are_authenticated_and_user_scoped(self):
        created = self.client.post('/api/complaints', data=self.create_payload()).get_json()
        own_reports = self.client.get('/api/complaints/mine')
        self.assertEqual(own_reports.status_code, 200)
        self.assertEqual(own_reports.get_json()['complaints'][0]['reference'], created['reference'])
        self.assertEqual(self.client.get('/api/notifications').status_code, 200)

        connection = civic_app.db()
        other_id = connection.execute(
            'INSERT INTO users(name,email,password,role) VALUES(?,?,?,?)',
            ('Private Account', 'voice-private@example.test', generate_password_hash('other-pass'), 'citizen')
        ).lastrowid
        connection.commit()
        connection.close()
        other_client = civic_app.app.test_client()
        with other_client.session_transaction() as session:
            session['uid'] = other_id
        self.assertEqual(other_client.get('/api/complaints/mine').get_json()['complaints'], [])
        self.assertEqual(other_client.get('/api/notifications').get_json()['unread'], 0)

        anonymous = civic_app.app.test_client()
        self.assertEqual(anonymous.get('/api/complaints/mine').status_code, 401)
        self.assertEqual(anonymous.get('/api/notifications').status_code, 401)

    def test_citizen_can_update_profile_location(self):
        profile = self.client.get('/profile')
        self.assertEqual(profile.status_code, 200)
        updated = self.client.post('/profile', data={
            'name': 'Updated Citizen',
            'district': 'Bagalkot',
            'taluk': 'Badami',
            'panchayat': 'Updated Panchayat',
            'village': 'Updated Village',
        })
        self.assertEqual(updated.status_code, 302)
        connection = civic_app.db()
        citizen = connection.execute(
            'SELECT name,district,taluk,panchayat,village FROM users WHERE id=?',
            (self.citizen_id,)
        ).fetchone()
        connection.close()
        self.assertEqual(tuple(citizen), (
            'Updated Citizen', 'Bagalkot', 'Badami', 'Updated Panchayat', 'Updated Village'
        ))


if __name__ == '__main__':
    unittest.main()
