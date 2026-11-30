(function () {
  const affirmative = {
    en: ['yes', 'correct', 'confirm', 'that is right', 'submit'],
    hi: ['हाँ', 'हां', 'सही', 'पुष्टि', 'भेजें'],
    kn: ['ಹೌದು', 'ಸರಿ', 'ದೃಢೀಕರಿಸಿ', 'ಕಳುಹಿಸಿ']
  };
  const negative = {
    en: ['no', 'change', 'edit', 'not right'],
    hi: ['नहीं', 'बदलें', 'सुधारें', 'गलत'],
    kn: ['ಇಲ್ಲ', 'ಬದಲಿಸಿ', 'ತಿದ್ದು', 'ತಪ್ಪು']
  };

  document.addEventListener('DOMContentLoaded', initialize);

  function initialize() {
    const conversation = document.getElementById('conversation');
    if (!conversation) return;
    const input = document.getElementById('voice-input');
    const mic = document.getElementById('mic-button');
    const review = document.getElementById('voice-review-panel');
    const reviewForm = document.getElementById('voice-review-form');
    const reviewTitle = document.getElementById('review-title');
    const reviewDescription = document.getElementById('review-description');
    const categorySelect = document.getElementById('review-category');
    const languageSelect = document.getElementById('assistant-language');
    const trackPanel = document.getElementById('track-panel');
    const trackResult = document.getElementById('track-result');
    const feedback = document.getElementById('voice-feedback');
    const authNote = document.getElementById('voice-auth-note');
    const locationControls = window.CivicLocations.initialize(reviewForm);
    let recognition = null;
    let transcriptFromSpeech = false;
    let transcriptConfidence = null;
    let submissionInProgress = false;
    let activeClientToken = null;
    let stage = 'describe';
    let mode = 'report';
    let issueText = '';
    let lastSpoken = '';
    let language = localStorage.getItem('civic-language') || 'en';
    let selectedCategory = 'Other';
    let priority = 'Low';
    let locationText = '';

    languageSelect.value = language;
    if (document.body.dataset.authenticated !== 'true') authNote.hidden = false;
    if (!window.CivicVoice || !window.CivicVoice.recognitionAvailable()) {
      mic.disabled = true;
      mic.classList.add('is-unavailable');
      mic.title = text('no_speech_api');
      document.getElementById('mic-help').textContent = text('status_manual');
      feedback.textContent = text('no_speech_api');
    } else {
      recognition = window.CivicVoice.createRecognition({
        onStart: () => {
        mic.classList.add('is-listening');
        mic.setAttribute('aria-label', text('mic_stop'));
        setState('status_listening');
        },
        onResult: (transcript, isFinal, confidence) => {
        input.value = transcript;
        transcriptFromSpeech = true;
        transcriptConfidence = confidence;
        if (isFinal && confidence !== null && confidence < 0.45) {
          feedback.textContent = text('low_confidence');
        }
        saveCurrentDraft();
        },
        onError: (error) => {
        const message = error === 'not-allowed' || error === 'service-not-allowed'
          ? text('microphone_denied')
          : text('recognition_error');
        feedback.textContent = message;
        setState('state_ready');
        },
        onEnd: () => {
        mic.classList.remove('is-listening');
        mic.setAttribute('aria-label', text('mic_start'));
        setState('state_ready');
        }
      });
    }

    function text(key, values) {
      return window.CivicI18n.text(key, values);
    }

    function setState(key) {
      document.getElementById('assistant-state').textContent = text(key);
    }

    function addMessage(role, content) {
      const article = document.createElement('article');
      article.className = 'message ' + (role === 'assistant' ? 'message-assistant' : 'message-user');
      const avatar = document.createElement('span');
      avatar.className = 'message-avatar';
      avatar.textContent = role === 'assistant' ? 'CF' : 'You';
      const body = document.createElement('div');
      body.className = 'message-content';
      const name = document.createElement('small');
      name.textContent = role === 'assistant' ? text('assistant_name') : (language === 'hi' ? 'आप' : language === 'kn' ? 'ನೀವು' : 'You');
      const message = document.createElement('p');
      message.textContent = content;
      body.append(name, message);
      article.append(avatar, body);
      conversation.appendChild(article);
      conversation.scrollTop = conversation.scrollHeight;
    }

    function speak(content) {
      lastSpoken = content;
      if (!window.CivicVoice || !window.CivicVoice.speak(content, language, {
        onStart: () => setState('status_speaking'),
        onEnd: () => setState('state_ready'),
        onError: () => setState('state_ready')
      })) {
        setState('state_ready');
      }
    }

    function respond(content, shouldSpeak) {
      addMessage('assistant', content);
      if (shouldSpeak !== false) speak(content);
      feedback.textContent = '';
    }

    function localSuggestion(textValue) {
      const value = textValue.toLowerCase();
      const words = [
        ['Water Leakage', ['water leak', 'leakage', 'pipe burst', 'ನೀರು ಸೋರಿಕೆ', 'ಪೈಪ್ ಒಡೆದು', 'पानी रिसाव', 'पाइप लीक']],
        ['Drinking Water', ['drinking water', 'water supply', 'no water', 'ಕುಡಿಯುವ ನೀರು', 'पेयजल', 'पीने का पानी']],
        ['Garbage', ['garbage', 'waste', 'litter', 'ಕಸ', 'कचरा', 'कूड़ा']],
        ['Sewage', ['sewage', 'sewer', 'drain', 'ಚರಂಡಿ', 'ಒಳಚರಂಡಿ', 'नाली', 'सीवर']],
        ['Road', ['pothole', 'road damage', 'broken road', 'ರಸ್ತೆ', 'ಗುಂಡಿ', 'सड़क', 'गड्ढा']],
        ['Street Light', ['streetlight', 'street light', 'lamp', 'ಬೀದಿ ದೀಪ', 'स्ट्रीट लाइट']]
      ];
      const match = words.find((entry) => entry[1].some((keyword) => value.includes(keyword)));
      const high = ['urgent', 'emergency', 'danger', 'accident', 'ತುರ್ತು', 'ಅಪಾಯ', 'आपातकाल', 'खतरा'];
      return {
        category: match ? match[0] : 'Other',
        priority: high.some((keyword) => value.includes(keyword)) ? 'High' : 'Low'
      };
    }

    async function suggest(textValue) {
      try {
        const response = await fetch('/api/suggest', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ text: textValue })
        });
        if (!response.ok) throw new Error('Suggestion service returned ' + response.status);
        return await response.json();
      } catch (error) {
        console.info('Using the local category suggestion while offline:', error.message);
        return localSuggestion(textValue);
      }
    }

    function answerGeneralQuestion(value) {
      const lower = value.toLocaleLowerCase();
      const has = (words) => words.some((word) => lower.includes(word));

      if (language === 'hi') {
        if (has(['कैसे', 'रजिस्टर', 'शिकायत दर्ज', 'रिपोर्ट करें', 'कैसे भर'])) {
          return 'शिकायत दर्ज करने के लिए समस्या का संक्षिप्त विवरण बताएँ। फिर जिला, तालुक और गाँव जाँचें, फोटो जोड़ सकते हैं, और अंतिम पुष्टि करने से पहले सभी विवरण पढ़कर भेजें।';
        }
        if (has(['कैसे ट्रैक', 'स्टेटस', 'स्थिति', 'रिपोर्ट कहाँ'])) {
          return 'अपनी Civic Fix आईडी CF के बाद छह अंकों के साथ बताएँ या “Track” दबाकर लिखें। उदाहरण: CF-000123। लॉग इन उसी खाते से करना आवश्यक है जिसमें रिपोर्ट दर्ज की गई थी।';
        }
        if (has(['श्रेणी', 'कैटेगरी', 'कौन सी समस्या'])) {
          return 'मुख्य श्रेणियाँ हैं: पानी का रिसाव, पेयजल, कचरा, सीवर या नाली, सड़क या गड्ढा, और स्ट्रीट लाइट। आप समीक्षा पैनल में श्रेणी बदल सकते हैं।';
        }
        if (has(['पहली बार', 'नया उपयोगकर्ता', 'मदद', 'कैसे उपयोग'])) {
          return 'पहले खाता बनाएँ। फिर माइक्रोफ़ोन दबाकर बोलें या टेक्स्ट लिखें। सहायक श्रेणी सुझाएगा; स्थान और विवरण जाँचें; हाँ कहकर या पुष्टि बटन दबाकर भेजें।';
        }
        if (has(['नोटिफिकेशन', 'सूचना', 'अधिसूचना'])) {
          return 'सिर पर घंटी आइकॉन पर जाकर नई और पुरानी सूचनाएँ देखें। शिकायत, असाइनमेंट, स्थिति और समाधान से जुड़ी सूचना पढ़ने के बाद उसे पढ़ा हुआ कर सकते हैं।';
        }
        if (has(['नमस्ते', 'हैलो', 'हाय', 'सहायक'])) {
          return 'नमस्ते! मैं Civic Fix सहायक हूँ। शिकायत दर्ज करना, स्थिति ट्रैक करना, श्रेणियाँ समझना या पहली बार उपयोग करना — इनमें क्या मदद चाहिए?';
        }
      } else if (language === 'kn') {
        if (has(['ಹೇಗೆ', 'ದಾಖಲ', 'ಫಿರ್ಯಾದ', 'complaint'])) {
          return 'ಸಮಸ್ಯೆಯ ಸಂಕ್ಷಿಪ್ತ ವಿವರಣೆಯನ್ನು ಹೇಳಿ. ನಂತರ ಜಿಲ್ಲೆ, ತಾಲುಕ್ ಮತ್ತು ಗ್ರಾಮವನ್ನು ಪರಿಶೀಲಿಸಿ, ಬೇಕಿದ್ದರೆ ಫೋಟೋ ಸೇರಿಸಿ ಮತ್ತು ಅಂತಿಮ ದೃಢೀಕರಣದ ನಂತರ ಸಲ್ಲಿಸಿ.';
        }
        if (has(['ಟ್ರ್ಯಾಕ್', 'ಸ್ಥಿತಿ', 'status'])) {
          return 'ನಿಮ್ಮ Civic Fix ಐಡಿ CF ಮತ್ತು ಆರು ಅಂಕಿಗಳೊಂದಿಗೆ ಹೇಳಿ ಅಥವಾ Track ಪಟ್ಟಿಯನ್ನು ಬಳಸಿ. ಉದಾಹರಣೆ: CF-000123. ದಾಖಲಿಸಿದ ಖಾತೆಯಿಂದ ಲಾಗಿನ್ ಆಗಿ.';
        }
        if (has(['ವಿಭಾಗ', 'ಕ್ಯಾಟಗರಿ', 'ಶ್ರೇಣಿ'])) {
          return 'ಮುಖ್ಯ ಶ್ರೇಣಿಗಳು: ನೀರು ಸೋರಿಕೆ, ಕುಡಿಯುವ ನೀರು, ಕಸ, ಚರಂಡಿ, ರಸ್ತೆ ಅಥವಾ ಗುಂಡಿ ಮತ್ತು ಬೀದಿ ದೀಪ. ಪರಿಶೀಲನಾ ಪ್ಯಾನಲ್‌ನಲ್ಲಿ ಶ್ರೇಣಿಯನ್ನು ಬದಲಾಯಿಸಬಹುದು.';
        }
        if (has(['ಮೊದಲ', 'ಹೆಲ್ಪ್', 'ಸಹಾಯ', 'ಹೊಸ'])) {
          return 'ಮೊದಲು ನಾಗರಿಕ ಖಾತೆ ಮಾಡಿ. ಮೈಕ್ರೋಫೋನ್ ಒತ್ತಿ ಅಥವಾ ಟೆಕ್ಸ್ಟ್ ಟೈಪ್ ಮಾಡಿ. ಸಹಾಯಕ ಶ್ರೇಣಿ ಸೂಚಿಸುತ್ತದೆ; ಸ್ಥಳ ಮತ್ತು ವಿವರಣೆ ಪರಿಶೀಲಿಸಿ ಮತ್ತು ದೃಢೀಕರಿಸಿ.';
        }
        if (has(['ಅಧಿಸೂಚನೆ', 'ನೋಟಿಫಿಕೇಶನ್', 'bell'])) {
          return 'ಮೇಲಿನ ಗಂಟೆ ಚಿಹ್ನೆಯನ್ನು ತೆರೆಯಿರಿ. ಸಲ್ಲಿಕೆ, ಹುದ್ದೆಯ ನಿಯೋಜನೆ, ಸ್ಥಿತಿ ಮತ್ತು ಪರಿಹಾರದ ಕುರಿತು ಹೊಸ ಅಧಿಸೂಚನೆಗಳನ್ನು ಗುರುತು ಮಾಡಬಹುದು.';
        }
        if (has(['ನಮಸ್ಕಾರ', 'ಹಲೋ', 'ಹಾಯ್'])) {
          return 'ನಮಸ್ಕಾರ! ನಾನು Civic Fix ಸಹಾಯಕ. शिकायत ದಾಖಲಿಸುವುದು, ಸ್ಥಿತಿ ಟ್ರಾಕ್ ಮಾಡುವುದು, ಶ್ರೇಣಿಗಳು ಅಥವಾ ಹೊಸ ಬಳಕೆ — ಯಾವುದರಲ್ಲಿ ಸಹಾಯ ಬೇಕು?';
        }
      } else {
        if (has(['track', 'status', 'progress']) && has(['cf-', 'cf ', 'reference', 'complaint', 'report'])) {
          return null;
        }
        if (has(['how', 'register', 'submit', 'report', 'complaint']) && has(['register', 'submit', 'report', 'complaint', 'how'])) {
          return 'To register a complaint, describe the problem, choose or edit the suggested category, confirm the district, taluk and village, optionally add a photo and location, then review and submit.';
        }
        if (has(['track', 'status', 'where is', 'progress'])) {
          return 'To track a complaint, enter or say a reference such as CF-000123. The status and history are available only in the account connected to the report.';
        }
        if (has(['category', 'categories', 'type of issue'])) {
          return 'Civic Fix categories include Water Leakage, Drinking Water, Garbage, Sewage, Road and Street Light. You can change the suggested category in the review panel.';
        }
        if (has(['first time', 'new user', 'help', 'how do i', 'how to use'])) {
          return 'Create a citizen account first. Speak or type the problem, review the category and location, edit any speech mistakes, then confirm and submit.';
        }
        if (has(['notification', 'notifications', 'bell', 'updates'])) {
          return 'Use the separate bell in the navigation to open the Notification centre. It stores complaint submissions, assignments, status changes, resolutions and announcements.';
        }
        if (has(['hello', 'hi ', 'hey', 'namaskara', 'namaste'])) {
          return 'Hello! I can help you register a complaint, explain categories, track a Civic Fix reference, or guide you as a first-time user.';
        }
      }
      return null;
    }

    function isMatch(textValue, words) {
      const lower = textValue.toLocaleLowerCase();
      return words[language].some((word) => lower.includes(word.toLocaleLowerCase()));
    }

    async function interpretLocation(utterance) {
      locationText = utterance;
      if (!locationControls) return;
      await locationControls.ready;
      const normalized = utterance.toLocaleLowerCase();
      const districtMatch = Array.from(locationControls.district.options)
        .find((option) => option.value && normalized.includes(option.value.toLocaleLowerCase()));
      if (districtMatch) {
        locationControls.district.value = districtMatch.value;
        await locationControls.loadTaluks();
        const talukMatch = Array.from(locationControls.taluk.options)
          .find((option) => option.value && normalized.includes(option.value.toLocaleLowerCase()));
        if (talukMatch) locationControls.taluk.value = talukMatch.value;
      }
      const villageMatch = utterance.match(/(?:village|my village|गाँव|गांव|ನಮ್ಮ ಗ್ರಾಮ|ಹಳ್ಳಿ)\s*(?:is|है|ಇದು|:|-)?\s*([^,.;]+)/i);
      if (villageMatch) document.getElementById('voice-village').value = villageMatch[1].trim();
      else if (!document.getElementById('voice-village').value.trim()) {
        const parts = utterance.split(/[,:;]/).map((part) => part.trim()).filter(Boolean);
        const last = parts[parts.length - 1] || '';
        if (last && last.toLocaleLowerCase() !== (talukMatchValue() || '').toLocaleLowerCase()) {
          document.getElementById('voice-village').value = last.replace(/^(village|गाँव|गांव|ಗ್ರಾಮ)\s*/i, '').trim();
        }
      }
      if (!districtMatch || !locationControls.taluk.value) {
        document.getElementById('gps-message').textContent = 'Please choose the district and taluk below if they were not recognized.';
      }
      saveCurrentDraft();
    }

    function talukMatchValue() {
      return locationControls ? locationControls.taluk.value : '';
    }

    function setReviewDetails(description) {
      review.hidden = false;
      reviewDescription.value = description;
      const titleCategory = window.CivicI18n.category(selectedCategory);
      reviewTitle.value = titleCategory + ' complaint';
      categorySelect.value = selectedCategory;
      categorySelect.dispatchEvent(new Event('change'));
      document.getElementById('review-priority').textContent = text('priority_' + priority.toLowerCase());
      document.getElementById('review-priority').className = 'priority-pill priority-' + priority.toLowerCase();
      saveCurrentDraft();
    }

    function saveCurrentDraft() {
      if (!window.CivicOffline) return;
      const data = {
        stage, mode, issueText, locationText, language, category: selectedCategory, priority,
        title: reviewTitle.value,
        description: reviewDescription.value,
        district: document.getElementById('voice-district').value,
        taluk: document.getElementById('voice-taluk').value,
        panchayat: document.getElementById('voice-panchayat').value,
        village: document.getElementById('voice-village').value,
        address: document.getElementById('voice-address').value,
        latitude: document.getElementById('voice-latitude').value,
        longitude: document.getElementById('voice-longitude').value
      };
      window.CivicOffline.saveDraft('voice-agent', data).catch((error) => {
        feedback.textContent = 'Could not save this draft locally: ' + error.message;
      });
    }

    function restoreDraft() {
      if (!window.CivicOffline) return;
      window.CivicOffline.loadDraft('voice-agent').then((data) => {
        if (!data) return;
        stage = data.stage || 'describe';
        mode = data.mode || 'report';
        issueText = data.issueText || '';
        locationText = data.locationText || '';
        selectedCategory = data.category || 'Other';
        priority = data.priority || 'Low';
        language = data.language || language;
        languageSelect.value = language;
        input.value = '';
        if (data.description) {
          setReviewDetails(data.description);
          reviewTitle.value = data.title || reviewTitle.value;
          categorySelect.value = data.category || 'Other';
          document.getElementById('voice-panchayat').value = data.panchayat || '';
          document.getElementById('voice-village').value = data.village || '';
          document.getElementById('voice-address').value = data.address || '';
          document.getElementById('voice-latitude').value = data.latitude || '';
          document.getElementById('voice-longitude').value = data.longitude || '';
          if (locationControls && data.district) {
            locationControls.ready.then(() => {
              locationControls.district.value = data.district;
              return locationControls.loadTaluks(data.taluk);
            });
          }
          addMessage('assistant', text('saved_offline'));
        }
      }).catch((error) => {
        feedback.textContent = 'A saved draft could not be opened: ' + error.message;
      });
    }

    async function handleResponse(rawText) {
      const value = rawText.trim();
      if (!value) {
        feedback.textContent = 'Type or speak a response first.';
        return;
      }
      const wasSpeech = transcriptFromSpeech;
      const confidence = transcriptConfidence;
      transcriptFromSpeech = false;
      transcriptConfidence = null;
      addMessage('user', value);
      input.value = '';
      setState('status_processing');
      const generalAnswer = answerGeneralQuestion(value);
      const asksTracking = /track|status|progress|स्थिति|ಸ್ಥಿತಿ/i.test(value);
      if (generalAnswer && !asksTracking) {
        mode = 'report';
        respond(generalAnswer);
        return;
      }
      if (mode === 'track') {
        const reference = value.match(/CF[\s-]*\d+/i);
        if (reference) {
          await track(reference[0]);
        } else {
          document.getElementById('track-reference').value = value;
          respond(text('track_prompt'));
        }
        return;
      }
      const mentionedReference = value.match(/CF[\s-]*\d+/i);
      if (mentionedReference && (value.toLowerCase().includes('track') || value.toLowerCase().includes('status'))) {
        mode = 'track';
        trackPanel.hidden = false;
        document.getElementById('track-reference').value = mentionedReference[0];
        await track(mentionedReference[0]);
        return;
      }
      if (stage === 'describe') {
        issueText = value;
        const result = await suggest(value);
        selectedCategory = result.category || 'Other';
        priority = result.priority || 'Low';
        setReviewDetails(issueText);
        stage = 'location';
        respond(text('ask_location', { category: window.CivicI18n.category(selectedCategory) }));
        return;
      }
      if (stage === 'location') {
        await interpretLocation(value);
        stage = 'confirm';
        setReviewDetails(issueText);
        const village = document.getElementById('voice-village').value || value;
        respond(text('ask_confirm', { category: window.CivicI18n.category(selectedCategory), village }));
        return;
      }
      if (stage === 'confirm') {
        if (isMatch(value, affirmative)) {
          if (wasSpeech && confidence !== null && confidence < 0.55) {
            respond(text('low_confidence'));
            input.focus();
            return;
          }
          await submitReport();
        } else if (isMatch(value, negative)) {
          review.hidden = false;
          reviewDescription.focus();
          stage = 'confirm';
          respond(text('correction'));
        } else {
          reviewDescription.value = value;
          issueText = value;
          saveCurrentDraft();
          respond(text('correction'));
        }
      }
    }

    function startListening() {
      if (!recognition) {
        feedback.textContent = text('no_speech_api');
        input.focus();
        return;
      }
      try {
        recognition.start(language);
      } catch (error) {
        feedback.textContent = text('recognition_error') + ' ' + error.message;
      }
    }

    function stopListening() {
      if (recognition) recognition.stop();
    }

    async function track(reference) {
      const resultBox = document.getElementById('track-result');
      const normalized = reference.replace(/\s+/g, '-').toUpperCase();
      document.getElementById('track-reference').value = normalized;
      resultBox.textContent = 'Looking up ' + normalized + '…';
      try {
        const response = await fetch('/api/complaints/track?reference=' + encodeURIComponent(normalized), { credentials: 'same-origin' });
        const result = await response.json();
        if (!response.ok) throw new Error(result.error || 'Could not find that report.');
        resultBox.replaceChildren();
        const card = document.createElement('div');
        card.className = 'track-result-card';
        const title = document.createElement('strong');
        title.textContent = result.reference + ' · ' + result.status;
        const summary = document.createElement('p');
        summary.textContent = result.title + ' · ' + window.CivicI18n.category(result.category) + ' · ' + result.village + ', ' + result.taluk;
        card.append(title, summary);
        result.history.forEach((event) => {
          const item = document.createElement('p');
          item.textContent = event.created + ' · ' + event.action.replaceAll('_', ' ') + (event.details ? ' — ' + event.details : '');
          card.appendChild(item);
        });
        resultBox.appendChild(card);
        respond(result.reference + ': ' + result.status + '. ' + result.title + '. ' + result.village + ', ' + result.taluk + '.', false);
        speak(result.reference + ': ' + result.status + '. ' + result.title + '.');
      } catch (error) {
        resultBox.textContent = error.message;
        respond(error.message);
      }
    }

    async function submitReport() {
      if (submissionInProgress) return;
      if (!reviewForm.reportValidity()) {
        stage = 'location';
        respond(text('missing_location'));
        document.getElementById('voice-district').focus();
        return;
      }
      if (document.body.dataset.authenticated !== 'true') {
        const message = 'Your details are ready. Log in to submit; the report will remain saved on this device.';
        respond(message);
      }
      const payload = {
        title: reviewTitle.value.trim(),
        description: reviewDescription.value.trim(),
        category: categorySelect.value,
        district: document.getElementById('voice-district').value,
        taluk: document.getElementById('voice-taluk').value,
        panchayat: document.getElementById('voice-panchayat').value.trim(),
        village: document.getElementById('voice-village').value.trim(),
        address: document.getElementById('voice-address').value.trim(),
        latitude: document.getElementById('voice-latitude').value,
        longitude: document.getElementById('voice-longitude').value,
        source: 'voice',
        client_token: activeClientToken || (activeClientToken = window.CivicOffline.newToken())
      };
      const photo = document.getElementById('voice-photo').files[0] || null;
      submissionInProgress = true;
      const submitButton = document.getElementById('confirm-report');
      submitButton.disabled = true;
      if (!navigator.onLine) {
        await saveOffline(payload, photo);
        submissionInProgress = false;
        submitButton.disabled = false;
        return;
      }
      const form = new FormData();
      Object.entries(payload).forEach(([key, value]) => form.append(key, value));
      if (photo) form.append('photo', photo);
      try {
        const response = await fetch('/api/complaints', { method: 'POST', body: form, credentials: 'same-origin' });
        const result = await response.json();
        if (response.status === 401) {
          await saveOffline(payload, photo);
          return;
        }
        if (response.status >= 500) {
          await saveOffline(payload, photo);
          return;
        }
        if (!response.ok) throw new Error(result.error || 'The report could not be submitted.');
        await window.CivicOffline.deleteDraft('voice-agent');
        activeClientToken = null;
        const message = text('submitted', { reference: result.reference });
        respond(message);
        if (result.duplicate_of) {
          feedback.textContent = text('duplicate_notice', { reference: 'CF-' + String(result.duplicate_of).padStart(6, '0') });
        } else {
          feedback.textContent = result.created ? 'Server-confirmed · ' + result.reference : 'Already synchronized · ' + result.reference;
        }
        reviewForm.reset();
        review.hidden = true;
        stage = 'describe';
        issueText = '';
      } catch (error) {
        if (!navigator.onLine || error instanceof TypeError) {
          await saveOffline(payload, photo);
        } else {
          feedback.textContent = error.message;
          respond(error.message);
        }
      } finally {
        submissionInProgress = false;
        submitButton.disabled = false;
      }
    }

    async function saveOffline(payload, photo) {
      try {
        const token = await window.CivicOffline.enqueue(payload, photo);
        await window.CivicOffline.deleteDraft('voice-agent');
        const message = text('saved_offline');
        respond(message);
        feedback.textContent = 'Local draft · LOCAL-' + token.slice(0, 8).toUpperCase() + ' · not server-confirmed';
        activeClientToken = null;
        review.hidden = true;
        reviewForm.reset();
        stage = 'describe';
        issueText = '';
      } catch (error) {
        feedback.textContent = 'Could not save offline report: ' + error.message;
      }
    }

    document.getElementById('send-response').addEventListener('click', () => handleResponse(input.value));
    input.addEventListener('keydown', (event) => {
      if (event.key === 'Enter' && (event.ctrlKey || event.metaKey)) {
        event.preventDefault();
        handleResponse(input.value);
      }
    });
    input.addEventListener('input', () => {
      transcriptFromSpeech = false;
      transcriptConfidence = null;
      saveCurrentDraft();
    });
    mic.addEventListener('click', () => mic.classList.contains('is-listening') ? stopListening() : startListening());
    document.getElementById('repeat-listening').addEventListener('click', startListening);
    document.getElementById('repeat-response').addEventListener('click', () => lastSpoken && speak(lastSpoken));
    document.getElementById('stop-speaking').addEventListener('click', () => {
      if (window.CivicVoice) window.CivicVoice.stopSpeaking();
      setState('state_ready');
    });
    document.getElementById('track-mode').addEventListener('click', () => {
      mode = 'track';
      trackPanel.hidden = false;
      trackPanel.scrollIntoView({ behavior: 'smooth', block: 'center' });
      respond(text('track_prompt'));
      document.getElementById('track-reference').focus();
    });
    document.getElementById('track-form').addEventListener('submit', (event) => {
      event.preventDefault();
      if (document.body.dataset.authenticated !== 'true') {
        feedback.textContent = 'Log in to track reports linked to your account.';
        return;
      }
      track(document.getElementById('track-reference').value);
    });
    reviewForm.addEventListener('submit', (event) => {
      event.preventDefault();
      submitReport();
    });
    reviewForm.addEventListener('input', saveCurrentDraft);
    document.getElementById('revise-report').addEventListener('click', () => {
      stage = 'confirm';
      reviewDescription.focus();
      saveCurrentDraft();
    });
    languageSelect.addEventListener('change', () => {
      language = languageSelect.value;
      localStorage.setItem('civic-language', language);
      window.CivicI18n.apply(language);
      respond(text('welcome_message'), false);
    });
    window.addEventListener('civic-language-change', (event) => {
      language = event.detail.language;
      languageSelect.value = language;
    });
    document.getElementById('gps-button').addEventListener('click', () => {
      const message = document.getElementById('gps-message');
      if (!navigator.geolocation) {
        message.textContent = 'Location is not supported by this browser. You can enter the village manually.';
        return;
      }
      message.textContent = 'Requesting location permission…';
      navigator.geolocation.getCurrentPosition(async (position) => {
        document.getElementById('voice-latitude').value = position.coords.latitude;
        document.getElementById('voice-longitude').value = position.coords.longitude;
        message.textContent = 'Current coordinates added. Finding address…';
        try {
          const location = await window.CivicLocations.reverseGeocode(position.coords.latitude, position.coords.longitude);
          if (location.district) {
            locationControls.district.value = location.district;
            await locationControls.loadTaluks(location.taluk || '');
          }
          const village = document.getElementById('voice-village');
          if (location.village && !village.value.trim()) village.value = location.village;
          const address = document.getElementById('voice-address');
          if (location.address && !address.value.trim()) address.value = location.address;
          message.textContent = location.fallback
            ? location.message
            : 'Address detected. Edit the district, taluk or village if needed.';
        } catch (error) {
          message.textContent = 'Coordinates added, but address lookup failed: ' + error.message;
        }
        saveCurrentDraft();
      }, (error) => {
        message.textContent = error.code === error.PERMISSION_DENIED
          ? 'Location permission was denied. Enter your village manually.'
          : 'Could not determine location. Enter your village manually.';
      }, { enableHighAccuracy: true, timeout: 15000, maximumAge: 0 });
    });
    if ('speechSynthesis' in window) {
      document.getElementById('repeat-response').disabled = false;
      window.speechSynthesis.getVoices();
    } else {
      document.getElementById('repeat-response').disabled = true;
      document.getElementById('stop-speaking').disabled = true;
    }
    restoreDraft();
  }
})();
