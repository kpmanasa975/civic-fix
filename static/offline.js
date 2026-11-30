(function () {
  const databaseName = 'civic-fix-local';
  const databaseVersion = 1;
  let openingDatabase;
  let syncing = false;

  function openDatabase() {
    if (!('indexedDB' in window)) return Promise.reject(new Error('IndexedDB is not available in this browser.'));
    if (openingDatabase) return openingDatabase;
    openingDatabase = new Promise((resolve, reject) => {
      const request = indexedDB.open(databaseName, databaseVersion);
      request.onupgradeneeded = () => {
        const database = request.result;
        if (!database.objectStoreNames.contains('drafts')) database.createObjectStore('drafts', { keyPath: 'id' });
        if (!database.objectStoreNames.contains('outbox')) database.createObjectStore('outbox', { keyPath: 'client_token' });
      };
      request.onsuccess = () => resolve(request.result);
      request.onerror = () => reject(request.error || new Error('Could not open local report storage.'));
      request.onblocked = () => reject(new Error('Close another Civic Fix tab to finish updating local storage.'));
    });
    return openingDatabase;
  }

  function storeRequest(storeName, mode, action) {
    return openDatabase().then((database) => new Promise((resolve, reject) => {
      const transaction = database.transaction(storeName, mode);
      const request = action(transaction.objectStore(storeName));
      request.onsuccess = () => resolve(request.result);
      request.onerror = () => reject(request.error || new Error('Local storage request failed.'));
      transaction.onabort = () => reject(transaction.error || new Error('Local storage transaction was cancelled.'));
    }));
  }

  async function updatePendingIndicator() {
    try {
      const queued = await storeRequest('outbox', 'readonly', (store) => store.getAll());
      const badge = document.getElementById('pending-count');
      if (badge) {
        badge.hidden = queued.length === 0;
        badge.textContent = queued.length ? queued.length + ' saved locally' : '';
      }
    } catch (error) {
      console.warn('Could not read the offline report queue:', error.message);
    }
  }

  function setConnectivity() {
    const status = document.getElementById('connectivity-status');
    const label = document.getElementById('connectivity-label');
    if (!status || !label) return;
    const online = navigator.onLine;
    status.classList.toggle('is-offline', !online);
    const language = window.CivicI18n ? window.CivicI18n.language() : 'en';
    const labels = {
      en: online ? 'Online' : 'Offline · saved drafts stay on this device',
      hi: online ? 'ऑनलाइन' : 'ऑफ़लाइन · ड्राफ़्ट इसी डिवाइस पर सुरक्षित हैं',
      kn: online ? 'ಆನ್‌ಲೈನ್' : 'ಆಫ್‌ಲೈನ್ · ಕರಡುಗಳು ಈ ಸಾಧನದಲ್ಲೇ ಉಳಿಯುತ್ತವೆ'
    };
    label.textContent = labels[language] || labels.en;
    updatePendingIndicator();
  }

  async function saveDraft(id, data) {
    await storeRequest('drafts', 'readwrite', (store) => store.put({ id, data, updatedAt: Date.now() }));
  }

  async function loadDraft(id) {
    const record = await storeRequest('drafts', 'readonly', (store) => store.get(id));
    return record ? record.data : null;
  }

  async function deleteDraft(id) {
    await storeRequest('drafts', 'readwrite', (store) => store.delete(id));
  }

  function makeClientToken() {
    if (window.crypto && typeof window.crypto.randomUUID === 'function') return window.crypto.randomUUID();
    return 'local-' + Date.now() + '-' + Math.random().toString(16).slice(2);
  }

  async function enqueue(payload, photo) {
    const item = Object.assign({}, payload, {
      client_token: payload.client_token || makeClientToken(),
      local_saved_at: Date.now(),
      photo: photo || null,
      sync_error: ''
    });
    await storeRequest('outbox', 'readwrite', (store) => store.put(item));
    await updatePendingIndicator();
    return item.client_token;
  }

  async function listQueued() {
    return storeRequest('outbox', 'readonly', (store) => store.getAll());
  }

  async function syncQueue() {
    if (syncing || !navigator.onLine || document.body.dataset.authenticated !== 'true') return;
    syncing = true;
    try {
      let queued;
      try {
        queued = await listQueued();
      } catch (error) {
        console.error('Could not load queued reports for synchronization:', error);
        return;
      }
      for (const item of queued) {
        try {
          const form = new FormData();
          Object.entries(item).forEach(([key, value]) => {
            if (key === 'photo' || key === 'local_saved_at' || key === 'sync_error' || value === null || value === undefined) return;
            form.append(key, String(value));
          });
          form.set('source', 'offline');
          if (item.photo) form.append('photo', item.photo, item.photo.name || 'report-photo.jpg');
          const response = await fetch('/api/complaints', { method: 'POST', body: form, credentials: 'same-origin' });
          const result = await response.json();
          if (response.status === 401) {
            setVoiceFeedback('Saved reports are waiting. Sign in to synchronize them.');
            break;
          }
          if (!response.ok) {
            item.sync_error = result.error || 'The server rejected this saved report.';
            await storeRequest('outbox', 'readwrite', (store) => store.put(item));
            setVoiceFeedback(item.sync_error);
            break;
          }
          await storeRequest('outbox', 'readwrite', (store) => store.delete(item.client_token));
          setVoiceFeedback('Saved report synchronized as ' + result.reference + '.');
        } catch (error) {
          console.warn('Report synchronization did not complete:', error.message);
          setVoiceFeedback('Could not reach the server. Your report remains saved on this device.');
          break;
        }
      }
    } finally {
      syncing = false;
      setConnectivity();
    }
  }

  function setVoiceFeedback(message) {
    const feedback = document.getElementById('voice-feedback');
    if (feedback) feedback.textContent = message;
  }

  window.CivicOffline = { saveDraft, loadDraft, deleteDraft, enqueue, listQueued, syncQueue, newToken: makeClientToken };
  window.addEventListener('online', () => {
    setConnectivity();
    syncQueue();
  });
  window.addEventListener('offline', setConnectivity);
  window.addEventListener('civic-language-change', setConnectivity);
  document.addEventListener('DOMContentLoaded', () => {
    setConnectivity();
    syncQueue();
    if ('serviceWorker' in navigator) {
      navigator.serviceWorker.register('/service-worker.js').catch((error) => {
        console.warn('Offline page caching is unavailable:', error.message);
      });
    }
  });
})();
