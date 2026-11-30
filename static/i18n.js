(function () {
  const copy = {
    en: {
      nav_home: 'Home', nav_voice: 'Voice assistant', nav_dashboard: 'Dashboard', nav_report: 'Report a problem', nav_about: 'About', nav_logout: 'Log out', nav_login: 'Log in', nav_signup: 'Create account',
      language_label: 'Language', online_status: 'Online', offline_status: 'Offline · saved drafts stay on this device', syncing_status: 'Syncing saved reports…', footer_note: 'A civic-tech demo. No government department integration is connected.',
      hero_lede: 'Report local problems naturally, in Kannada, Hindi or English. Civic Fix helps organise your report and follow its progress.',
      hero_voice: 'Try the voice assistant', hero_create: 'Create a citizen account', voice_card_title: 'Tell us what happened', voice_card_subtitle: 'In your own words', sample_status: 'Status: In progress',
      language_prompt: 'Speak in the language you’re comfortable with', how_eyebrow: 'HOW CIVIC FIX WORKS', how_title: 'From a spoken concern to a trackable report', how_intro: 'A simple, guided flow designed for first-time smartphone users and busy communities.',
      step_one_title: 'Speak naturally', step_one_copy: 'Describe a water leak, broken road, waste issue or another local problem in your preferred language.',
      step_two_title: 'Review together', step_two_copy: 'Check the suggested category and location. Edit the words or details before you confirm.',
      step_three_title: 'Keep track', step_three_copy: 'Get a Civic Fix reference ID, see updates and follow the report from your dashboard.',
      demo_notice_title: 'A transparent prototype', demo_notice_copy: 'Reports are stored by this demo application. Civic Fix is not connected to a government system, and an in-app assignment does not mean an authority has received the complaint.',
      voice_eyebrow: 'CIVIC FIX VOICE ASSISTANT', voice_title: 'Let’s make your report, together.', voice_intro: 'Speak freely. We’ll suggest a category, ask about the location and read the details back before submitting.',
      voice_language: 'Conversation language', state_ready: 'Ready when you are', assistant_name: 'Civic Fix assistant', welcome_message: 'Namaskara! Welcome to Civic Fix. What problem are you facing in your area?',
      mic_help: 'Tap the microphone to speak. Live text appears below; edit it before sending.', text_fallback_label: 'Speak or type your response', text_fallback_placeholder: 'Or type what you would like to say…',
      speech_hint: 'Speech support varies by browser. Editing is always okay.', send: 'Send', your_choices: 'YOU’RE IN CONTROL', voice_steps_title: 'Your report, your words',
      guide_speak: 'Describe the issue naturally.', guide_check: 'Edit the recognized text if needed.', guide_confirm: 'Review everything before confirmation.',
      track_voice: 'Track a complaint by voice or ID', voice_privacy: 'Your microphone is only activated when you press the button. Speech recognition is provided by your browser.',
      login_to_submit: 'Log in', login_to_submit_suffix: 'to submit or synchronize your saved reports.',
      review_eyebrow: 'YOUR REPORT', review_title: 'Please check these details', issue_title: 'Short title', category_label: 'Suggested category',
      description_label: 'What happened? Edit anything that was misheard.', district_label: 'District', taluk_label: 'Taluk', panchayat_label: 'Gram Panchayat (optional)',
      village_label: 'Village', address_label: 'Landmark or nearby place (optional)', use_location: 'Use my location', location_optional: 'Location permission is optional.',
      photo_optional: 'Add a photo (optional)', edit_report: 'Keep editing', confirm_report: 'Confirm and submit', track_eyebrow: 'COMPLAINT TRACKING',
      track_title: 'Follow a report', track_intro: 'Say “track CF-000123” or enter your Civic Fix reference ID.', track_id_label: 'Complaint reference ID', track_button: 'Track',
      status_listening: 'Listening… speak naturally', status_processing: 'Understanding your report…', status_speaking: 'Speaking…', status_manual: 'Speech recognition is not available; type your response instead.',
      mic_start: 'Start speaking', mic_stop: 'Stop listening', assistant_welcome: 'Namaskara! Welcome to Civic Fix. What problem are you facing in your area?',
      ask_location: 'I understood your concern as {category}. Which district, taluk and village is affected? You can say the names or choose them below.',
      ask_confirm: 'Please review your report. It is about {category} in {village}. Say “yes” or press Confirm and submit, or choose Keep editing.',
      correction: 'No problem. Edit any field below, then confirm when ready.', missing_location: 'Please choose a district and taluk, and enter the village before submitting.',
      submitted: 'Your report is registered. Your Civic Fix reference is {reference}. This is a demo record, not a submission to a government department.',
      saved_offline: 'Saved on this device as a draft. It has not been submitted to the server. It will sync when you are online and signed in.',
      track_prompt: 'Tell me the Civic Fix ID you want to track, for example CF-000123.',
      no_speech_api: 'This browser does not support speech recognition. You can still type your report and use text-to-speech if available.',
      recognition_error: 'I could not capture that speech. Please try again or type your response.',
      microphone_denied: 'Microphone access was denied. Allow it in your browser settings or type your response.',
      low_confidence: 'I may have misheard you. No report was submitted. Please repeat, edit the transcript, or review and confirm the details.',
      duplicate_notice: 'This report was grouped with a similar open report ({reference}). Your report still has its own reference.',
      category_water: 'Water leakage', category_drinking: 'Drinking water', category_garbage: 'Garbage collection', category_sewage: 'Drainage and sewage', category_road: 'Road damage and potholes', category_light: 'Streetlight', category_other: 'Other civic issue',
      priority_high: 'High priority', priority_medium: 'Medium priority', priority_low: 'Standard priority',
      report_eyebrow: 'CITIZEN REPORT', report_title: 'Tell us what needs attention.', report_intro: 'Use the form, or try the voice assistant for a guided conversation. Your details stay editable until you submit.',
      report_voice_link: 'Prefer to speak? Open the voice assistant', issue_details: 'Issue details', edit_before_submit: 'You can edit any suggested detail.',
      location_details: 'Location', location_hint: 'Choose the district and taluk, then enter your village.', submit_report: 'Submit report',
      server_confirmation_note: 'A report is confirmed only after the server returns a Civic Fix reference ID.',
      what_happens_next: 'What happens next?', next_step_review: 'We suggest a category and demo priority.', next_step_group: 'Similar reports from the same area may be grouped.',
      next_step_track: 'You receive an ID to track the status.', no_gov_integration: 'Civic Fix is a prototype. It does not send reports to a government office.',
      signup_eyebrow: 'JOIN CIVIC FIX', login_eyebrow: 'WELCOME BACK', signup_title: 'Create your citizen account', login_title: 'Log in to Civic Fix',
      full_name: 'Full name', email_label: 'Email', password_label: 'Password', your_village: 'Your village', signup_button: 'Create account',
      login_button: 'Log in', already_account: 'Already registered?', need_account: 'New citizen?', demo_data_note: 'Use sample information only. This is not an official government service.',
      hello: 'Hello', dashboard_voice_cta: 'Report by voice', dashboard_form_link: 'Use the form instead', total_complaints: 'Total reports',
      pending_complaints: 'Pending', progress_complaints: 'In progress', resolved_complaints: 'Resolved', high_priority: 'High priority',
      analytics_eyebrow: 'OVERVIEW', category_analytics: 'Reports by category', area_analytics: 'By district and taluk', demo_analytics: 'Demo analytics',
      no_analytics: 'Reports will appear here after submission.', reference_id: 'Reference', status_label: 'Status', priority_label: 'Priority',
      department: 'Demo routing group', empty_reports_title: 'No reports yet', empty_reports_copy: 'When a report is submitted, it will appear here.',
      start_report: 'Start a report', profile_eyebrow: 'YOUR PROFILE', recent_activity: 'RECENT ACTIVITY', updates_title: 'Updates',
      notifications: 'NOTIFICATIONS', no_updates: 'No activity to show yet.', no_notifications: 'You’re all caught up.', confirm_password: 'Confirm password',
      create_staff: 'Create staff account', remove_staff: 'Remove', no_staff: 'No department staff yet.', duplicate_groups: 'Similar report groups',
      no_duplicate_groups: 'No similar groups yet.', unlink_duplicate: 'Unlink', back_dashboard: 'Back to dashboard', assigned_staff: 'Assigned staff',
      created_at: 'Reported', resolution_remarks: 'Resolution remarks', citizen_feedback: 'Citizen feedback', complaint_history: 'REPORT HISTORY',
      timeline_title: 'Status timeline', admin_actions: 'ADMIN ACTIONS', assignment_title: 'Assign report', save_assignment: 'Save assignment',
      update_status: 'Update status', staff_actions: 'STAFF WORKSPACE', update_report: 'Update this report', submit_evidence: 'Submit work evidence',
      evidence_hint: 'After photo required; before photo optional. JPG, PNG, or WEBP up to 5 MB each (7 MB total). The citizen verifies completion.', before_photo: 'Before photo', before_photo_optional: 'Before work photo (optional)',
      after_photo: 'After photo', photo_confirm: 'I confirm these photos belong to this report.', send_for_review: 'Send for citizen review',
      request_extension: 'Request deadline extension', your_review: 'YOUR REVIEW', citizen_review_title: 'Was the issue fixed?',
      citizen_review_copy: 'Review the staff evidence. You decide whether this report is complete.', feedback_label: 'Your feedback',
      rating_label: 'Rate the resolution', confirm_close: 'Confirm solved', reopen_report: 'Reopen', next_step: 'NEXT STEP',
      status_explanation: 'This is the current status recorded by Civic Fix demo logic. Check the timeline for updates.',
      manage_workers: 'Manage staff', send_reminders: 'Send overdue reminders'
    },
    hi: {
      nav_home: 'होम', nav_voice: 'वॉइस सहायक', nav_dashboard: 'डैशबोर्ड', nav_report: 'समस्या दर्ज करें', nav_about: 'परिचय', nav_logout: 'लॉग आउट', nav_login: 'लॉग इन', nav_signup: 'खाता बनाएँ',
      language_label: 'भाषा', online_status: 'ऑनलाइन', offline_status: 'ऑफ़लाइन · ड्राफ़्ट इसी डिवाइस पर सुरक्षित हैं', syncing_status: 'सहेजी गई रिपोर्ट सिंक हो रही हैं…', footer_note: 'नागरिक तकनीक डेमो। किसी सरकारी विभाग से जुड़ा नहीं है।',
      hero_lede: 'कन्नड़, हिन्दी या अंग्रेज़ी में अपने इलाके की समस्या बताइए। Civic Fix आपकी रिपोर्ट व्यवस्थित करने और उसकी स्थिति देखने में मदद करता है।',
      hero_voice: 'वॉइस सहायक आज़माएँ', hero_create: 'नागरिक खाता बनाएँ', voice_card_title: 'बताइए क्या हुआ', voice_card_subtitle: 'अपने शब्दों में', sample_status: 'स्थिति: काम जारी',
      language_prompt: 'जिस भाषा में सहज हों, उसी में बोलें', how_eyebrow: 'CIVIC FIX कैसे काम करता है', how_title: 'बोली गई समस्या से ट्रैक होने वाली रिपोर्ट तक', how_intro: 'पहली बार स्मार्टफोन इस्तेमाल करने वालों और समुदायों के लिए सरल मार्गदर्शित प्रक्रिया।',
      step_one_title: 'स्वाभाविक रूप से बोलें', step_one_copy: 'पानी का रिसाव, टूटी सड़क, कचरा या किसी अन्य स्थानीय समस्या को अपनी पसंद की भाषा में बताएँ।',
      step_two_title: 'साथ में जाँचें', step_two_copy: 'सुझाई गई श्रेणी और स्थान जाँचें। पुष्टि से पहले शब्द या विवरण बदल सकते हैं।',
      step_three_title: 'स्थिति देखें', step_three_copy: 'Civic Fix संदर्भ आईडी पाएँ, अपडेट देखें और डैशबोर्ड से रिपोर्ट ट्रैक करें।',
      demo_notice_title: 'पारदर्शी प्रोटोटाइप', demo_notice_copy: 'रिपोर्ट इस डेमो ऐप में रखी जाती हैं। Civic Fix किसी सरकारी प्रणाली से जुड़ा नहीं है; ऐप में असाइन होना विभाग को रिपोर्ट मिलने का प्रमाण नहीं है।',
      voice_eyebrow: 'CIVIC FIX वॉइस सहायक', voice_title: 'आइए, मिलकर आपकी रिपोर्ट बनाएँ।', voice_intro: 'स्वाभाविक रूप से बोलें। हम श्रेणी सुझाएँगे, स्थान पूछेंगे और भेजने से पहले विवरण दोहराएँगे।',
      voice_language: 'बातचीत की भाषा', state_ready: 'जब आप तैयार हों', assistant_name: 'Civic Fix सहायक', welcome_message: 'नमस्कार! Civic Fix में आपका स्वागत है। आपके इलाके में क्या समस्या है?',
      mic_help: 'बोलने के लिए माइक्रोफ़ोन दबाएँ। पहचाना गया लाइव पाठ नीचे आएगा; भेजने से पहले सुधारें।', text_fallback_label: 'अपना जवाब बोलें या लिखें', text_fallback_placeholder: 'या अपना जवाब यहाँ लिखें…',
      speech_hint: 'बोलने की सुविधा ब्राउज़र पर निर्भर करती है। लिखे हुए शब्द बदल सकते हैं।', send: 'भेजें', your_choices: 'नियंत्रण आपके पास है', voice_steps_title: 'आपकी रिपोर्ट, आपके शब्द',
      guide_speak: 'समस्या को स्वाभाविक रूप से बताएँ।', guide_check: 'ज़रूरत हो तो पहचाने गए शब्द बदलें।', guide_confirm: 'पुष्टि से पहले सभी विवरण जाँचें।',
      track_voice: 'आवाज़ या आईडी से रिपोर्ट ट्रैक करें', voice_privacy: 'माइक्रोफ़ोन केवल बटन दबाने पर चालू होता है। आवाज़ पहचान आपके ब्राउज़र द्वारा की जाती है।',
      login_to_submit: 'लॉग इन करें', login_to_submit_suffix: 'ताकि रिपोर्ट भेजें या सहेजी रिपोर्ट सिंक करें।',
      review_eyebrow: 'आपकी रिपोर्ट', review_title: 'कृपया विवरण जाँचें', issue_title: 'छोटा शीर्षक', category_label: 'सुझाई गई श्रेणी',
      description_label: 'क्या हुआ? गलत पहचाने गए शब्द बदलें।', district_label: 'ज़िला', taluk_label: 'तालुक', panchayat_label: 'ग्राम पंचायत (वैकल्पिक)',
      village_label: 'गाँव', address_label: 'नज़दीकी जगह या पहचान (वैकल्पिक)', use_location: 'मेरी जगह इस्तेमाल करें', location_optional: 'स्थान की अनुमति वैकल्पिक है।',
      photo_optional: 'फ़ोटो जोड़ें (वैकल्पिक)', edit_report: 'संपादन जारी रखें', confirm_report: 'पुष्टि करके भेजें', track_eyebrow: 'शिकायत ट्रैकिंग',
      track_title: 'रिपोर्ट की स्थिति देखें', track_intro: '“CF-000123 ट्रैक करें” कहें या Civic Fix आईडी लिखें।', track_id_label: 'शिकायत संदर्भ आईडी', track_button: 'ट्रैक करें',
      status_listening: 'सुन रहे हैं… स्वाभाविक रूप से बोलें', status_processing: 'आपकी रिपोर्ट समझ रहे हैं…', status_speaking: 'बोल रहे हैं…', status_manual: 'आवाज़ पहचान उपलब्ध नहीं है; जवाब लिखें।',
      mic_start: 'बोलना शुरू करें', mic_stop: 'सुनना रोकें', assistant_welcome: 'नमस्कार! Civic Fix में आपका स्वागत है। आपके इलाके में क्या समस्या है?',
      ask_location: 'समस्या को {category} के रूप में समझा गया। यह किस ज़िले, तालुक और गाँव में है? नाम बोलें या नीचे चुनें।',
      ask_confirm: 'कृपया रिपोर्ट जाँचें। यह {village} में {category} की समस्या है। “हाँ” कहें या पुष्टि करके भेजें दबाएँ; बदलाव के लिए संपादन जारी रखें चुनें।',
      correction: 'कोई बात नहीं। नीचे विवरण बदलें और तैयार होने पर पुष्टि करें।', missing_location: 'भेजने से पहले ज़िला, तालुक चुनें और गाँव लिखें।',
      submitted: 'आपकी रिपोर्ट दर्ज हो गई। Civic Fix संदर्भ आईडी {reference} है। यह डेमो रिकॉर्ड है, सरकारी विभाग को भेजी गई रिपोर्ट नहीं।',
      saved_offline: 'ड्राफ़्ट इसी डिवाइस पर सहेजा गया है। सर्वर पर नहीं भेजा गया। ऑनलाइन होकर लॉग इन करने पर सिंक होगा।',
      track_prompt: 'जिस Civic Fix आईडी को ट्रैक करना है, वह बताएँ; उदाहरण: CF-000123।',
      no_speech_api: 'इस ब्राउज़र में आवाज़ पहचान उपलब्ध नहीं है। आप रिपोर्ट लिख सकते हैं और टेक्स्ट-टू-स्पीच उपलब्ध हो तो सुन सकते हैं।',
      recognition_error: 'आवाज़ समझ नहीं आई। फिर कोशिश करें या जवाब लिखें।',
      microphone_denied: 'माइक्रोफ़ोन की अनुमति नहीं मिली। ब्राउज़र सेटिंग में अनुमति दें या जवाब लिखें।',
      low_confidence: 'शायद आवाज़ गलत सुनी गई। कोई रिपोर्ट नहीं भेजी गई। फिर बोलें, ट्रांसक्रिप्ट सुधारें या विवरण जाँचकर पुष्टि करें।',
      duplicate_notice: 'यह रिपोर्ट मिलती-जुलती खुली रिपोर्ट ({reference}) के साथ समूहित की गई। आपकी रिपोर्ट की अलग आईडी है।',
      category_water: 'पानी का रिसाव', category_drinking: 'पीने का पानी', category_garbage: 'कचरा संग्रह', category_sewage: 'नाली और सीवेज', category_road: 'सड़क और गड्ढे', category_light: 'स्ट्रीटलाइट', category_other: 'अन्य नागरिक समस्या',
      priority_high: 'उच्च प्राथमिकता', priority_medium: 'मध्यम प्राथमिकता', priority_low: 'सामान्य प्राथमिकता',
      report_eyebrow: 'नागरिक रिपोर्ट', report_title: 'बताइए कहाँ ध्यान देने की ज़रूरत है।', report_intro: 'फ़ॉर्म भरें या मार्गदर्शित बातचीत के लिए वॉइस सहायक आज़माएँ। भेजने से पहले विवरण बदल सकते हैं।',
      report_voice_link: 'बोलकर बताना चाहते हैं? वॉइस सहायक खोलें', issue_details: 'समस्या का विवरण', edit_before_submit: 'सुझाए गए विवरण बदल सकते हैं।',
      location_details: 'स्थान', location_hint: 'ज़िला और तालुक चुनें, फिर गाँव लिखें।', submit_report: 'रिपोर्ट भेजें',
      server_confirmation_note: 'रिपोर्ट तभी दर्ज मानी जाएगी जब सर्वर Civic Fix आईडी लौटाए।',
      what_happens_next: 'इसके बाद क्या होगा?', next_step_review: 'हम श्रेणी और डेमो प्राथमिकता सुझाते हैं।', next_step_group: 'एक ही इलाके की मिलती-जुलती रिपोर्ट समूहित हो सकती हैं।',
      next_step_track: 'स्थिति देखने के लिए आपको आईडी मिलेगी।', no_gov_integration: 'Civic Fix प्रोटोटाइप है। यह सरकारी कार्यालय को रिपोर्ट नहीं भेजता।',
      signup_eyebrow: 'CIVIC FIX से जुड़ें', login_eyebrow: 'वापस स्वागत है', signup_title: 'नागरिक खाता बनाएँ', login_title: 'Civic Fix में लॉग इन करें',
      full_name: 'पूरा नाम', email_label: 'ईमेल', password_label: 'पासवर्ड', your_village: 'आपका गाँव', signup_button: 'खाता बनाएँ',
      login_button: 'लॉग इन', already_account: 'पहले से पंजीकृत?', need_account: 'नए नागरिक?', demo_data_note: 'केवल नमूना जानकारी दें। यह आधिकारिक सरकारी सेवा नहीं है।',
      hello: 'नमस्ते', dashboard_voice_cta: 'आवाज़ से रिपोर्ट करें', dashboard_form_link: 'इसके बजाय फ़ॉर्म इस्तेमाल करें', total_complaints: 'कुल रिपोर्ट',
      pending_complaints: 'लंबित', progress_complaints: 'काम जारी', resolved_complaints: 'निस्तारित', high_priority: 'उच्च प्राथमिकता',
      analytics_eyebrow: 'अवलोकन', category_analytics: 'श्रेणी के अनुसार रिपोर्ट', area_analytics: 'ज़िला और तालुक के अनुसार', demo_analytics: 'डेमो आँकड़े',
      no_analytics: 'रिपोर्ट भेजने पर यहाँ दिखेंगी।', reference_id: 'संदर्भ', status_label: 'स्थिति', priority_label: 'प्राथमिकता',
      department: 'डेमो रूटिंग समूह', empty_reports_title: 'अभी कोई रिपोर्ट नहीं', empty_reports_copy: 'रिपोर्ट भेजने पर वह यहाँ दिखाई देगी।',
      start_report: 'रिपोर्ट शुरू करें', profile_eyebrow: 'आपकी प्रोफ़ाइल', recent_activity: 'हाल की गतिविधि', updates_title: 'अपडेट',
      notifications: 'सूचनाएँ', no_updates: 'अभी कोई गतिविधि नहीं।', no_notifications: 'कोई नई सूचना नहीं।', confirm_password: 'पासवर्ड की पुष्टि करें',
      create_staff: 'स्टाफ खाता बनाएँ', remove_staff: 'हटाएँ', no_staff: 'अभी विभाग का कोई स्टाफ नहीं।', duplicate_groups: 'मिलती-जुलती रिपोर्ट के समूह',
      no_duplicate_groups: 'अभी समान समूह नहीं हैं।', unlink_duplicate: 'लिंक हटाएँ', back_dashboard: 'डैशबोर्ड पर वापस जाएँ', assigned_staff: 'नियुक्त स्टाफ',
      created_at: 'रिपोर्ट समय', resolution_remarks: 'समाधान की टिप्पणी', citizen_feedback: 'नागरिक की प्रतिक्रिया', complaint_history: 'रिपोर्ट इतिहास',
      timeline_title: 'स्थिति की समयरेखा', admin_actions: 'प्रशासक के कार्य', assignment_title: 'रिपोर्ट नियुक्त करें', save_assignment: 'नियुक्ति सहेजें',
      update_status: 'स्थिति अपडेट करें', staff_actions: 'स्टाफ कार्यक्षेत्र', update_report: 'रिपोर्ट अपडेट करें', submit_evidence: 'काम का प्रमाण भेजें',
      evidence_hint: 'बाद की फ़ोटो ज़रूरी है; पहले की फ़ोटो वैकल्पिक है। JPG, PNG या WEBP, प्रत्येक 5 MB तक (कुल 7 MB)। नागरिक काम की पुष्टि करेगा।', before_photo: 'काम से पहले की फ़ोटो', before_photo_optional: 'काम से पहले की फ़ोटो (वैकल्पिक)',
      after_photo: 'काम के बाद की फ़ोटो', photo_confirm: 'मैं पुष्टि करता/करती हूँ कि ये फ़ोटो इसी रिपोर्ट की हैं।', send_for_review: 'नागरिक समीक्षा के लिए भेजें',
      request_extension: 'समय बढ़ाने का अनुरोध', your_review: 'आपकी समीक्षा', citizen_review_title: 'क्या समस्या ठीक हुई?',
      citizen_review_copy: 'स्टाफ का प्रमाण देखें। रिपोर्ट पूरी है या नहीं, इसका निर्णय आप करें।', feedback_label: 'आपकी प्रतिक्रिया',
      rating_label: 'समाधान को रेट करें', confirm_close: 'समाधान की पुष्टि करें', reopen_report: 'फिर से खोलें', next_step: 'अगला कदम',
      status_explanation: 'यह Civic Fix डेमो में दर्ज वर्तमान स्थिति है। अपडेट के लिए समयरेखा देखें।',
      manage_workers: 'स्टाफ प्रबंधन', send_reminders: 'लंबित रिमाइंडर भेजें'
    },
    kn: {
      nav_home: 'ಮುಖಪುಟ', nav_voice: 'ಧ್ವನಿ ಸಹಾಯಕ', nav_dashboard: 'ಡ್ಯಾಶ್‌ಬೋರ್ಡ್', nav_report: 'ಸಮಸ್ಯೆ ವರದಿ', nav_about: 'ನಮ್ಮ ಬಗ್ಗೆ', nav_logout: 'ಲಾಗ್ ಔಟ್', nav_login: 'ಲಾಗಿನ್', nav_signup: 'ಖಾತೆ ತೆರೆಯಿರಿ',
      language_label: 'ಭಾಷೆ', online_status: 'ಆನ್‌ಲೈನ್', offline_status: 'ಆಫ್‌ಲೈನ್ · ಕರಡುಗಳು ಈ ಸಾಧನದಲ್ಲೇ ಉಳಿಯುತ್ತವೆ', syncing_status: 'ಉಳಿಸಿದ ವರದಿಗಳನ್ನು ಸಿಂಕ್ ಮಾಡಲಾಗುತ್ತಿದೆ…', footer_note: 'ನಾಗರಿಕ ತಂತ್ರಜ್ಞಾನ ಡೆಮೊ. ಯಾವುದೇ ಸರ್ಕಾರಿ ಇಲಾಖೆಗೆ ಸಂಪರ್ಕವಿಲ್ಲ.',
      hero_lede: 'ಕನ್ನಡ, ಹಿಂದಿ ಅಥವಾ ಇಂಗ್ಲಿಷ್‌ನಲ್ಲಿ ನಿಮ್ಮ ಪ್ರದೇಶದ ಸಮಸ್ಯೆ ತಿಳಿಸಿ. ವರದಿಯನ್ನು ಸರಿಯಾಗಿ ದಾಖಲಿಸಿ ಅದರ ಸ್ಥಿತಿ ನೋಡಲು Civic Fix ಸಹಾಯ ಮಾಡುತ್ತದೆ.',
      hero_voice: 'ಧ್ವನಿ ಸಹಾಯಕ ಪ್ರಯತ್ನಿಸಿ', hero_create: 'ನಾಗರಿಕ ಖಾತೆ ತೆರೆಯಿರಿ', voice_card_title: 'ಏನಾಯಿತು ತಿಳಿಸಿ', voice_card_subtitle: 'ನಿಮ್ಮದೇ ಮಾತಿನಲ್ಲಿ', sample_status: 'ಸ್ಥಿತಿ: ಕೆಲಸ ನಡೆಯುತ್ತಿದೆ',
      language_prompt: 'ನಿಮಗೆ ಅನುಕೂಲವಾದ ಭಾಷೆಯಲ್ಲಿ ಮಾತನಾಡಿ', how_eyebrow: 'CIVIC FIX ಹೇಗೆ ಕೆಲಸ ಮಾಡುತ್ತದೆ', how_title: 'ಮಾತಿನ ಸಮಸ್ಯೆಯಿಂದ ಟ್ರ್ಯಾಕ್ ಮಾಡಬಹುದಾದ ವರದಿವರೆಗೆ', how_intro: 'ಮೊದಲ ಬಾರಿಗೆ ಸ್ಮಾರ್ಟ್‌ಫೋನ್ ಬಳಸುವವರಿಗೆ ಮತ್ತು ಸಮುದಾಯಗಳಿಗೆ ಸರಳ ಮಾರ್ಗದರ್ಶಿ.',
      step_one_title: 'ಸಹಜವಾಗಿ ಮಾತನಾಡಿ', step_one_copy: 'ನೀರಿನ ಸೋರಿಕೆ, ಹಾಳಾದ ರಸ್ತೆ, ಕಸ ಅಥವಾ ಬೇರೆ ಸ್ಥಳೀಯ ಸಮಸ್ಯೆಯನ್ನು ನಿಮ್ಮ ಭಾಷೆಯಲ್ಲಿ ವಿವರಿಸಿ.',
      step_two_title: 'ಒಟ್ಟಿಗೆ ಪರಿಶೀಲಿಸಿ', step_two_copy: 'ಸೂಚಿಸಿದ ವರ್ಗ ಮತ್ತು ಸ್ಥಳ ಪರಿಶೀಲಿಸಿ. ದೃಢೀಕರಿಸುವ ಮೊದಲು ವಿವರಗಳನ್ನು ತಿದ್ದಬಹುದು.',
      step_three_title: 'ಸ್ಥಿತಿ ತಿಳಿಯಿರಿ', step_three_copy: 'Civic Fix ಉಲ್ಲೇಖ ಸಂಖ್ಯೆ ಪಡೆದು, ನವೀಕರಣಗಳನ್ನು ನೋಡಿ, ಡ್ಯಾಶ್‌ಬೋರ್ಡ್‌ನಲ್ಲಿ ವರದಿಯನ್ನು ಟ್ರ್ಯಾಕ್ ಮಾಡಿ.',
      demo_notice_title: 'ಪಾರದರ್ಶಕ ಮಾದರಿ', demo_notice_copy: 'ವರದಿಗಳು ಈ ಡೆಮೊ ಅಪ್ಲಿಕೇಶನ್‌ನಲ್ಲಿ ಉಳಿಯುತ್ತವೆ. Civic Fix ಯಾವುದೇ ಸರ್ಕಾರಿ ವ್ಯವಸ್ಥೆಗೆ ಸಂಪರ್ಕಗೊಂಡಿಲ್ಲ; ಒಳಗಿನ ಹಂಚಿಕೆ ಎಂದರೆ ಇಲಾಖೆಗೆ ದೂರು ತಲುಪಿದೆ ಎಂದಲ್ಲ.',
      voice_eyebrow: 'CIVIC FIX ಧ್ವನಿ ಸಹಾಯಕ', voice_title: 'ನಿಮ್ಮ ವರದಿಯನ್ನು ಒಟ್ಟಿಗೆ ಸಿದ್ಧಪಡಿಸೋಣ.', voice_intro: 'ಸಹಜವಾಗಿ ಮಾತನಾಡಿ. ನಾವು ವರ್ಗ ಸೂಚಿಸಿ, ಸ್ಥಳ ಕೇಳಿ, ಕಳುಹಿಸುವ ಮೊದಲು ವಿವರಗಳನ್ನು ಓದಿ ಹೇಳುತ್ತೇವೆ.',
      voice_language: 'ಸಂಭಾಷಣೆಯ ಭಾಷೆ', state_ready: 'ನೀವು ಸಿದ್ಧರಾದಾಗ', assistant_name: 'Civic Fix ಸಹಾಯಕ', welcome_message: 'ನಮಸ್ಕಾರ! Civic Fix ಗೆ ಸ್ವಾಗತ. ನಿಮ್ಮ ಪ್ರದೇಶದಲ್ಲಿ ಯಾವ ಸಮಸ್ಯೆ ಇದೆ?',
      mic_help: 'ಮಾತನಾಡಲು ಮೈಕ್ರೊಫೋನ್ ಒತ್ತಿ. ಗುರುತಿಸಿದ ಪಠ್ಯ ಕೆಳಗೆ ಕಾಣುತ್ತದೆ; ಕಳುಹಿಸುವ ಮೊದಲು ತಿದ್ದುಪಡಿ ಮಾಡಿ.', text_fallback_label: 'ನಿಮ್ಮ ಉತ್ತರವನ್ನು ಮಾತನಾಡಿ ಅಥವಾ ಟೈಪ್ ಮಾಡಿ', text_fallback_placeholder: 'ಅಥವಾ ನಿಮ್ಮ ಉತ್ತರವನ್ನು ಇಲ್ಲಿ ಟೈಪ್ ಮಾಡಿ…',
      speech_hint: 'ಧ್ವನಿ ಸೌಲಭ್ಯ ಬ್ರೌಸರ್ ಮೇಲೆ ಅವಲಂಬಿತವಾಗಿದೆ. ಗುರುತಿಸಿದ ಪಠ್ಯವನ್ನು ತಿದ್ದಬಹುದು.', send: 'ಕಳುಹಿಸಿ', your_choices: 'ನಿಯಂತ್ರಣ ನಿಮ್ಮ ಕೈಯಲ್ಲಿ', voice_steps_title: 'ನಿಮ್ಮ ವರದಿ, ನಿಮ್ಮ ಮಾತು',
      guide_speak: 'ಸಮಸ್ಯೆಯನ್ನು ಸಹಜವಾಗಿ ವಿವರಿಸಿ.', guide_check: 'ತಪ್ಪಾಗಿ ಗುರುತಿಸಿದ ಪದಗಳನ್ನು ತಿದ್ದಿ.', guide_confirm: 'ದೃಢೀಕರಣದ ಮೊದಲು ಎಲ್ಲಾ ವಿವರ ಪರಿಶೀಲಿಸಿ.',
      track_voice: 'ಧ್ವನಿ ಅಥವಾ ಐಡಿಯಿಂದ ವರದಿ ಟ್ರ್ಯಾಕ್ ಮಾಡಿ', voice_privacy: 'ನೀವು ಬಟನ್ ಒತ್ತಿದಾಗ ಮಾತ್ರ ಮೈಕ್ರೊಫೋನ್ ಚಾಲನೆಯಾಗುತ್ತದೆ. ಧ್ವನಿ ಗುರುತಿಸುವಿಕೆಯನ್ನು ನಿಮ್ಮ ಬ್ರೌಸರ್ ಒದಗಿಸುತ್ತದೆ.',
      login_to_submit: 'ಲಾಗಿನ್ ಮಾಡಿ', login_to_submit_suffix: 'ವರದಿ ಕಳುಹಿಸಲು ಅಥವಾ ಉಳಿಸಿದ ವರದಿಗಳನ್ನು ಸಿಂಕ್ ಮಾಡಲು.',
      review_eyebrow: 'ನಿಮ್ಮ ವರದಿ', review_title: 'ದಯವಿಟ್ಟು ವಿವರ ಪರಿಶೀಲಿಸಿ', issue_title: 'ಸಣ್ಣ ಶೀರ್ಷಿಕೆ', category_label: 'ಸೂಚಿಸಿದ ವರ್ಗ',
      description_label: 'ಏನಾಯಿತು? ತಪ್ಪಾಗಿ ಗುರುತಿಸಿದ ಪದಗಳನ್ನು ತಿದ್ದಿ.', district_label: 'ಜಿಲ್ಲೆ', taluk_label: 'ತಾಲ್ಲೂಕು', panchayat_label: 'ಗ್ರಾಮ ಪಂಚಾಯಿತಿ (ಐಚ್ಛಿಕ)',
      village_label: 'ಗ್ರಾಮ', address_label: 'ಹತ್ತಿರದ ಸ್ಥಳ ಅಥವಾ ಗುರುತು (ಐಚ್ಛಿಕ)', use_location: 'ನನ್ನ ಸ್ಥಳ ಬಳಸಿ', location_optional: 'ಸ್ಥಳ ಅನುಮತಿ ಐಚ್ಛಿಕವಾಗಿದೆ.',
      photo_optional: 'ಫೋಟೋ ಸೇರಿಸಿ (ಐಚ್ಛಿಕ)', edit_report: 'ತಿದ್ದುಪಡಿ ಮುಂದುವರಿಸಿ', confirm_report: 'ದೃಢೀಕರಿಸಿ ಕಳುಹಿಸಿ', track_eyebrow: 'ದೂರು ಟ್ರ್ಯಾಕಿಂಗ್',
      track_title: 'ವರದಿಯ ಸ್ಥಿತಿ ನೋಡಿ', track_intro: '“CF-000123 ಟ್ರ್ಯಾಕ್” ಎಂದು ಹೇಳಿ ಅಥವಾ Civic Fix ಉಲ್ಲೇಖ ಸಂಖ್ಯೆಯನ್ನು ನಮೂದಿಸಿ.', track_id_label: 'ದೂರು ಉಲ್ಲೇಖ ಸಂಖ್ಯೆ', track_button: 'ಟ್ರ್ಯಾಕ್ ಮಾಡಿ',
      status_listening: 'ಕೇಳಲಾಗುತ್ತಿದೆ… ಸಹಜವಾಗಿ ಮಾತನಾಡಿ', status_processing: 'ನಿಮ್ಮ ವರದಿ ಅರ್ಥಮಾಡಿಕೊಳ್ಳಲಾಗುತ್ತಿದೆ…', status_speaking: 'ಮಾತನಾಡುತ್ತಿದೆ…', status_manual: 'ಈ ಬ್ರೌಸರ್‌ನಲ್ಲಿ ಧ್ವನಿ ಗುರುತಿಸುವಿಕೆ ಲಭ್ಯವಿಲ್ಲ; ಉತ್ತರವನ್ನು ಟೈಪ್ ಮಾಡಿ.',
      mic_start: 'ಮಾತನಾಡಲು ಪ್ರಾರಂಭಿಸಿ', mic_stop: 'ಕೇಳುವುದನ್ನು ನಿಲ್ಲಿಸಿ', assistant_welcome: 'ನಮಸ್ಕಾರ! Civic Fix ಗೆ ಸ್ವಾಗತ. ನಿಮ್ಮ ಪ್ರದೇಶದಲ್ಲಿ ಯಾವ ಸಮಸ್ಯೆ ಇದೆ?',
      ask_location: 'ನಿಮ್ಮ ಸಮಸ್ಯೆಯನ್ನು {category} ಎಂದು ಅರ್ಥಮಾಡಿಕೊಂಡಿದ್ದೇನೆ. ಯಾವ ಜಿಲ್ಲೆ, ತಾಲ್ಲೂಕು ಮತ್ತು ಗ್ರಾಮದಲ್ಲಿ ಇದು ಸಂಭವಿಸಿದೆ? ಹೆಸರು ಹೇಳಿ ಅಥವಾ ಕೆಳಗೆ ಆಯ್ಕೆಮಾಡಿ.',
      ask_confirm: 'ದಯವಿಟ್ಟು ವರದಿ ಪರಿಶೀಲಿಸಿ. {village} ನಲ್ಲಿ {category} ಸಮಸ್ಯೆಯಾಗಿದೆ. “ಹೌದು” ಎಂದು ಹೇಳಿ ಅಥವಾ ದೃಢೀಕರಿಸಿ ಕಳುಹಿಸಿ ಒತ್ತಿ; ತಿದ್ದುಪಡಿ ಮಾಡಲು ಸಂಪಾದಿಸಿ.',
      correction: 'ಪರವಾಗಿಲ್ಲ. ಕೆಳಗಿನ ವಿವರಗಳನ್ನು ತಿದ್ದು, ಸಿದ್ಧವಾದಾಗ ದೃಢೀಕರಿಸಿ.', missing_location: 'ಕಳುಹಿಸುವ ಮೊದಲು ಜಿಲ್ಲೆ, ತಾಲ್ಲೂಕು ಆಯ್ಕೆಮಾಡಿ ಮತ್ತು ಗ್ರಾಮದ ಹೆಸರು ನಮೂದಿಸಿ.',
      submitted: 'ನಿಮ್ಮ ವರದಿ ದಾಖಲಾಗಿದೆ. Civic Fix ಉಲ್ಲೇಖ ಸಂಖ್ಯೆ {reference}. ಇದು ಡೆಮೊ ದಾಖಲೆಯಷ್ಟೇ; ಸರ್ಕಾರಿ ಇಲಾಖೆಗೆ ಕಳುಹಿಸಿದ ವರದಿ ಅಲ್ಲ.',
      saved_offline: 'ಕರಡು ಈ ಸಾಧನದಲ್ಲೇ ಉಳಿಸಲಾಗಿದೆ. ಸರ್ವರ್‌ಗೆ ಕಳುಹಿಸಲಾಗಿಲ್ಲ. ಆನ್‌ಲೈನ್‌ನಲ್ಲಿ ಲಾಗಿನ್ ಆದಾಗ ಸಿಂಕ್ ಆಗುತ್ತದೆ.',
      track_prompt: 'ಟ್ರ್ಯಾಕ್ ಮಾಡಬೇಕಾದ Civic Fix ಐಡಿ ತಿಳಿಸಿ; ಉದಾಹರಣೆ: CF-000123.',
      no_speech_api: 'ಈ ಬ್ರೌಸರ್ ಧ್ವನಿ ಗುರುತಿಸುವಿಕೆಯನ್ನು ಬೆಂಬಲಿಸುವುದಿಲ್ಲ. ವರದಿಯನ್ನು ಟೈಪ್ ಮಾಡಬಹುದು; ಪಠ್ಯ-ಧ್ವನಿ ಲಭ್ಯವಿದ್ದರೆ ಕೇಳಬಹುದು.',
      recognition_error: 'ಮಾತು ಗುರುತಿಸಲಾಗಲಿಲ್ಲ. ಮತ್ತೆ ಪ್ರಯತ್ನಿಸಿ ಅಥವಾ ಉತ್ತರವನ್ನು ಟೈಪ್ ಮಾಡಿ.',
      microphone_denied: 'ಮೈಕ್ರೊಫೋನ್ ಅನುಮತಿ ನಿರಾಕರಿಸಲಾಗಿದೆ. ಬ್ರೌಸರ್ ಸೆಟ್ಟಿಂಗ್‌ನಲ್ಲಿ ಅನುಮತಿ ನೀಡಿ ಅಥವಾ ಉತ್ತರವನ್ನು ಟೈಪ್ ಮಾಡಿ.',
      low_confidence: 'ನಿಮ್ಮ ಮಾತು ತಪ್ಪಾಗಿ ಕೇಳಿರಬಹುದು. ವರದಿ ಸಲ್ಲಿಸಲಾಗಿಲ್ಲ. ಮತ್ತೆ ಹೇಳಿ, ಪಠ್ಯ ತಿದ್ದುಪಡಿ ಮಾಡಿ ಅಥವಾ ವಿವರ ಪರಿಶೀಲಿಸಿ ದೃಢೀಕರಿಸಿ.',
      duplicate_notice: 'ಈ ವರದಿಯನ್ನು ಹೋಲುವ ತೆರೆದ ವರದಿ ({reference}) ಜೊತೆಗೆ ಗುಂಪು ಮಾಡಲಾಗಿದೆ. ನಿಮ್ಮ ವರದಿಗೂ ಪ್ರತ್ಯೇಕ ಉಲ್ಲೇಖ ಸಂಖ್ಯೆ ಇದೆ.',
      category_water: 'ನೀರಿನ ಸೋರಿಕೆ', category_drinking: 'ಕುಡಿಯುವ ನೀರು', category_garbage: 'ಕಸ ಸಂಗ್ರಹ', category_sewage: 'ಚರಂಡಿ ಮತ್ತು ಒಳಚರಂಡಿ', category_road: 'ರಸ್ತೆ ಹಾನಿ ಮತ್ತು ಗುಂಡಿಗಳು', category_light: 'ಬೀದಿ ದೀಪ', category_other: 'ಇತರೆ ನಾಗರಿಕ ಸಮಸ್ಯೆ',
      priority_high: 'ಹೆಚ್ಚಿನ ಆದ್ಯತೆ', priority_medium: 'ಮಧ್ಯಮ ಆದ್ಯತೆ', priority_low: 'ಸಾಮಾನ್ಯ ಆದ್ಯತೆ',
      report_eyebrow: 'ನಾಗರಿಕ ವರದಿ', report_title: 'ಗಮನ ಕೊಡಬೇಕಾದ ಸಮಸ್ಯೆ ತಿಳಿಸಿ.', report_intro: 'ಫಾರ್ಮ್ ಬಳಸಿ ಅಥವಾ ಮಾರ್ಗದರ್ಶಿತ ಸಂಭಾಷಣೆಗೆ ಧ್ವನಿ ಸಹಾಯಕ ಪ್ರಯತ್ನಿಸಿ. ಕಳುಹಿಸುವ ಮೊದಲು ವಿವರಗಳನ್ನು ತಿದ್ದಬಹುದು.',
      report_voice_link: 'ಮಾತನಾಡಲು ಇಷ್ಟವೇ? ಧ್ವನಿ ಸಹಾಯಕ ತೆರೆಯಿರಿ', issue_details: 'ಸಮಸ್ಯೆಯ ವಿವರ', edit_before_submit: 'ಸೂಚಿಸಿದ ವಿವರಗಳನ್ನು ತಿದ್ದಬಹುದು.',
      location_details: 'ಸ್ಥಳ', location_hint: 'ಜಿಲ್ಲೆ ಮತ್ತು ತಾಲ್ಲೂಕು ಆಯ್ಕೆಮಾಡಿ, ನಂತರ ಗ್ರಾಮದ ಹೆಸರು ನಮೂದಿಸಿ.', submit_report: 'ವರದಿ ಕಳುಹಿಸಿ',
      server_confirmation_note: 'ಸರ್ವರ್ Civic Fix ಉಲ್ಲೇಖ ಸಂಖ್ಯೆ ನೀಡಿದ ನಂತರವೇ ವರದಿ ದೃಢೀಕರಿಸಲಾಗುತ್ತದೆ.',
      what_happens_next: 'ಮುಂದೆ ಏನಾಗುತ್ತದೆ?', next_step_review: 'ನಾವು ವರ್ಗ ಮತ್ತು ಡೆಮೊ ಆದ್ಯತೆ ಸೂಚಿಸುತ್ತೇವೆ.', next_step_group: 'ಒಂದೇ ಪ್ರದೇಶದ ಹೋಲುವ ವರದಿಗಳನ್ನು ಗುಂಪು ಮಾಡಬಹುದು.',
      next_step_track: 'ಸ್ಥಿತಿ ನೋಡಲು ನಿಮಗೆ ಐಡಿ ಸಿಗುತ್ತದೆ.', no_gov_integration: 'Civic Fix ಒಂದು ಮಾದರಿ. ಇದು ಸರ್ಕಾರಿ ಕಚೇರಿಗೆ ವರದಿ ಕಳುಹಿಸುವುದಿಲ್ಲ.',
      signup_eyebrow: 'CIVIC FIX ಸೇರಿ', login_eyebrow: 'ಮತ್ತೆ ಸ್ವಾಗತ', signup_title: 'ನಾಗರಿಕ ಖಾತೆ ತೆರೆಯಿರಿ', login_title: 'Civic Fix ಗೆ ಲಾಗಿನ್ ಮಾಡಿ',
      full_name: 'ಪೂರ್ಣ ಹೆಸರು', email_label: 'ಇಮೇಲ್', password_label: 'ಪಾಸ್‌ವರ್ಡ್', your_village: 'ನಿಮ್ಮ ಗ್ರಾಮ', signup_button: 'ಖಾತೆ ತೆರೆಯಿರಿ',
      login_button: 'ಲಾಗಿನ್', already_account: 'ಈಗಾಗಲೇ ನೋಂದಾಯಿಸಿದ್ದೀರಾ?', need_account: 'ಹೊಸ ನಾಗರಿಕರೇ?', demo_data_note: 'ಮಾದರಿ ಮಾಹಿತಿಯನ್ನು ಮಾತ್ರ ಬಳಸಿ. ಇದು ಅಧಿಕೃತ ಸರ್ಕಾರಿ ಸೇವೆಯಲ್ಲ.',
      hello: 'ನಮಸ್ಕಾರ', dashboard_voice_cta: 'ಧ್ವನಿಯಲ್ಲಿ ವರದಿ ಮಾಡಿ', dashboard_form_link: 'ಫಾರ್ಮ್ ಬಳಸಿ', total_complaints: 'ಒಟ್ಟು ವರದಿಗಳು',
      pending_complaints: 'ಬಾಕಿ', progress_complaints: 'ನಡೆಯುತ್ತಿದೆ', resolved_complaints: 'ಪರಿಹರಿಸಲಾಗಿದೆ', high_priority: 'ಹೆಚ್ಚಿನ ಆದ್ಯತೆ',
      analytics_eyebrow: 'ಅವಲೋಕನ', category_analytics: 'ವರ್ಗದ ಪ್ರಕಾರ ವರದಿಗಳು', area_analytics: 'ಜಿಲ್ಲೆ ಮತ್ತು ತಾಲ್ಲೂಕಿನ ಪ್ರಕಾರ', demo_analytics: 'ಡೆಮೊ ವಿಶ್ಲೇಷಣೆ',
      no_analytics: 'ವರದಿ ಸಲ್ಲಿಸಿದ ನಂತರ ಇಲ್ಲಿ ಕಾಣುತ್ತದೆ.', reference_id: 'ಉಲ್ಲೇಖ', status_label: 'ಸ್ಥಿತಿ', priority_label: 'ಆದ್ಯತೆ',
      department: 'ಡೆಮೊ ಹಂಚಿಕೆ ಗುಂಪು', empty_reports_title: 'ಇನ್ನೂ ವರದಿಗಳಿಲ್ಲ', empty_reports_copy: 'ವರದಿ ಸಲ್ಲಿಸಿದಾಗ ಇಲ್ಲಿ ಕಾಣುತ್ತದೆ.',
      start_report: 'ವರದಿ ಪ್ರಾರಂಭಿಸಿ', profile_eyebrow: 'ನಿಮ್ಮ ಪ್ರೊಫೈಲ್', recent_activity: 'ಇತ್ತೀಚಿನ ಚಟುವಟಿಕೆ', updates_title: 'ನವೀಕರಣಗಳು',
      notifications: 'ಅಧಿಸೂಚನೆಗಳು', no_updates: 'ಇನ್ನೂ ಚಟುವಟಿಕೆ ಇಲ್ಲ.', no_notifications: 'ಹೊಸ ಅಧಿಸೂಚನೆಗಳಿಲ್ಲ.', confirm_password: 'ಪಾಸ್‌ವರ್ಡ್ ದೃಢೀಕರಿಸಿ',
      create_staff: 'ಸಿಬ್ಬಂದಿ ಖಾತೆ ರಚಿಸಿ', remove_staff: 'ತೆಗೆದುಹಾಕಿ', no_staff: 'ಇನ್ನೂ ಇಲಾಖೆಯ ಸಿಬ್ಬಂದಿ ಇಲ್ಲ.', duplicate_groups: 'ಹೋಲುವ ವರದಿ ಗುಂಪುಗಳು',
      no_duplicate_groups: 'ಇನ್ನೂ ಹೋಲುವ ಗುಂಪುಗಳಿಲ್ಲ.', unlink_duplicate: 'ಲಿಂಕ್ ತೆಗೆದುಹಾಕಿ', back_dashboard: 'ಡ್ಯಾಶ್‌ಬೋರ್ಡ್‌ಗೆ ಹಿಂತಿರುಗಿ', assigned_staff: 'ನಿಯೋಜಿತ ಸಿಬ್ಬಂದಿ',
      created_at: 'ವರದಿ ಸಮಯ', resolution_remarks: 'ಪರಿಹಾರದ ಟಿಪ್ಪಣಿ', citizen_feedback: 'ನಾಗರಿಕರ ಪ್ರತಿಕ್ರಿಯೆ', complaint_history: 'ವರದಿ ಇತಿಹಾಸ',
      timeline_title: 'ಸ್ಥಿತಿ ಕಾಲರೇಖೆ', admin_actions: 'ನಿರ್ವಾಹಕರ ಕ್ರಮಗಳು', assignment_title: 'ವರದಿ ನಿಯೋಜಿಸಿ', save_assignment: 'ನಿಯೋಜನೆ ಉಳಿಸಿ',
      update_status: 'ಸ್ಥಿತಿ ನವೀಕರಿಸಿ', staff_actions: 'ಸಿಬ್ಬಂದಿ ಕಾರ್ಯಕ್ಷೇತ್ರ', update_report: 'ವರದಿ ನವೀಕರಿಸಿ', submit_evidence: 'ಕೆಲಸದ ಸಾಕ್ಷಿ ಕಳುಹಿಸಿ',
      evidence_hint: 'ಕೆಲಸದ ನಂತರದ ಫೋಟೋ ಕಡ್ಡಾಯ; ಮೊದಲುಗಿನ ಫೋಟೋ ಐಚ್ಛಿಕ. JPG, PNG ಅಥವಾ WEBP, ಪ್ರತಿಯೊಂದು 5 MB ವರೆಗೆ (ಒಟ್ಟು 7 MB). ನಾಗರಿಕರು ಕೆಲಸವನ್ನು ಪರಿಶೀಲಿಸುತ್ತಾರೆ.', before_photo: 'ಕೆಲಸಕ್ಕೂ ಮುನ್ನದ ಫೋಟೋ', before_photo_optional: 'ಕೆಲಸಕ್ಕೂ ಮುನ್ನದ ಫೋಟೋ (ಐಚ್ಛಿಕ)',
      after_photo: 'ಕೆಲಸದ ನಂತರದ ಫೋಟೋ', photo_confirm: 'ಈ ಫೋಟೋಗಳು ಈ ವರದಿಗೆ ಸೇರಿವೆ ಎಂದು ದೃಢೀಕರಿಸುತ್ತೇನೆ.', send_for_review: 'ನಾಗರಿಕರ ಪರಿಶೀಲನೆಗೆ ಕಳುಹಿಸಿ',
      request_extension: 'ಗಡುವು ವಿಸ್ತರಣೆ ವಿನಂತಿ', your_review: 'ನಿಮ್ಮ ಪರಿಶೀಲನೆ', citizen_review_title: 'ಸಮಸ್ಯೆ ಪರಿಹಾರವಾಯಿತೇ?',
      citizen_review_copy: 'ಸಿಬ್ಬಂದಿಯ ಸಾಕ್ಷಿ ನೋಡಿ. ವರದಿ ಪೂರ್ಣಗೊಂಡಿದೆಯೇ ಎಂದು ನೀವು ನಿರ್ಧರಿಸಿ.', feedback_label: 'ನಿಮ್ಮ ಪ್ರತಿಕ್ರಿಯೆ',
      rating_label: 'ಪರಿಹಾರಕ್ಕೆ ರೇಟಿಂಗ್ ನೀಡಿ', confirm_close: 'ಪರಿಹಾರ ದೃಢೀಕರಿಸಿ', reopen_report: 'ಮತ್ತೆ ತೆರೆಯಿರಿ', next_step: 'ಮುಂದಿನ ಹಂತ',
      status_explanation: 'ಇದು Civic Fix ಡೆಮೊದಲ್ಲಿ ದಾಖಲಾದ ಪ್ರಸ್ತುತ ಸ್ಥಿತಿ. ನವೀಕರಣಗಳಿಗೆ ಕಾಲರೇಖೆ ನೋಡಿ.',
      manage_workers: 'ಸಿಬ್ಬಂದಿ ನಿರ್ವಹಣೆ', send_reminders: 'ಬಾಕಿ ನೆನಪಿಸುವಿಕೆ ಕಳುಹಿಸಿ'
    }
  };

  const categoryKeys = {
    'Water Leakage': 'category_water', 'Drinking Water': 'category_drinking', Garbage: 'category_garbage',
    Sewage: 'category_sewage', Road: 'category_road', 'Street Light': 'category_light', Other: 'category_other'
  };

  function applyLanguage(language) {
    const active = copy[language] ? language : 'en';
    document.documentElement.lang = active === 'kn' ? 'kn' : active === 'hi' ? 'hi' : 'en';
    document.querySelectorAll('[data-i18n]').forEach((element) => {
      const value = copy[active][element.dataset.i18n];
      if (value) element.textContent = value;
    });
    document.querySelectorAll('[data-i18n-placeholder]').forEach((element) => {
      const value = copy[active][element.dataset.i18nPlaceholder];
      if (value) element.setAttribute('placeholder', value);
    });
    document.querySelectorAll('[data-category-select]').forEach((select) => {
      Array.from(select.options).forEach((option) => {
        const key = categoryKeys[option.value];
        if (key) option.textContent = copy[active][key];
      });
    });
    const globalSelect = document.getElementById('global-language');
    if (globalSelect && globalSelect.value !== active) globalSelect.value = active;
    window.dispatchEvent(new CustomEvent('civic-language-change', { detail: { language: active } }));
  }

  window.CivicI18n = {
    language: () => localStorage.getItem('civic-language') || 'en',
    text: (key, values) => {
      let value = copy[window.CivicI18n.language()]?.[key] || copy.en[key] || key;
      Object.entries(values || {}).forEach(([name, replacement]) => {
        value = value.replaceAll('{' + name + '}', String(replacement));
      });
      return value;
    },
    category: (name) => {
      const key = categoryKeys[name];
      return key ? copy[window.CivicI18n.language()]?.[key] || name : name;
    },
    apply: applyLanguage
  };

  document.addEventListener('DOMContentLoaded', () => {
    const select = document.getElementById('global-language');
    const saved = window.CivicI18n.language();
    if (select) {
      select.value = saved;
      select.addEventListener('change', () => {
        localStorage.setItem('civic-language', select.value);
        applyLanguage(select.value);
      });
    }
    applyLanguage(saved);
  });
})();
