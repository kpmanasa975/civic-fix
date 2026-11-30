(function () {
  const languageTags = { en: 'en', hi: 'hi', kn: 'kn' };
  const text = {
    en: {
      listening: 'Listening. Speak a command or ask for help.',
      unsupported: 'Speech recognition is not available in this browser. You can still use the navigation and type.',
      permission: 'Microphone access was denied. Allow microphone access in browser settings or use text navigation.',
      retry: 'I could not hear that clearly. Please repeat or use the page links.',
      help: 'Try: open dashboard, report a problem, open community, open notifications, track CF-000123, or ask which department handles roads.',
      submittedEmail: 'Email transcription captured. Check it carefully, then enter your password using the keyboard.',
      emailPrompt: 'Please log in to view private complaint information.',
      error: 'I could not complete that request. Please try again or use the page controls.',
      route: 'Opening {page}.',
      dept: '{category} issues are routed to {department}. This is demo routing, not an official government connection.',
      general: 'Civic Fix helps citizens report local issues, follow complaint progress, and see official community work updates. Try the voice assistant to report, or open your dashboard to see your own complaints.'
    },
    hi: {
      listening: 'सुन रहे हैं। कोई आदेश बोलें या सहायता पूछें।',
      unsupported: 'इस ब्राउज़र में आवाज़ पहचान उपलब्ध नहीं है। आप मेनू या लिखकर आगे बढ़ सकते हैं।',
      permission: 'माइक्रोफ़ोन अनुमति नहीं मिली। ब्राउज़र सेटिंग में अनुमति दें या मेनू इस्तेमाल करें।',
      retry: 'आवाज़ साफ़ नहीं सुनाई दी। फिर बोलें या पेज लिंक चुनें।',
      help: 'कहें: डैशबोर्ड खोलें, समस्या दर्ज करें, समुदाय खोलें, सूचनाएँ खोलें, या CF-000123 की स्थिति पूछें।',
      submittedEmail: 'ईमेल पहचाना गया। जाँच लें और पासवर्ड कीबोर्ड से दर्ज करें।',
      emailPrompt: 'निजी शिकायत जानकारी देखने के लिए लॉग इन करें।',
      error: 'अनुरोध पूरा नहीं हुआ। फिर कोशिश करें या पेज के बटन इस्तेमाल करें।',
      route: '{page} खोल रहे हैं।',
      dept: '{category} समस्याएँ {department} विभाग को भेजी जाती हैं। यह डेमो रूटिंग है।',
      general: 'Civic Fix में स्थानीय समस्याएँ दर्ज करें, शिकायत की प्रगति देखें और सार्वजनिक कार्य अपडेट पाएँ।'
    },
    kn: {
      listening: 'ಕೇಳುತ್ತಿದ್ದೇನೆ. ಆದೇಶ ಹೇಳಿ ಅಥವಾ ಸಹಾಯ ಕೇಳಿ.',
      unsupported: 'ಈ ಬ್ರೌಸರ್‌ನಲ್ಲಿ ಧ್ವನಿ ಗುರುತಿಸುವಿಕೆ ಲಭ್ಯವಿಲ್ಲ. ಮೆನು ಅಥವಾ ಪಠ್ಯವನ್ನು ಬಳಸಿ.',
      permission: 'ಮೈಕ್ರೊಫೋನ್ ಅನುಮತಿ ನಿರಾಕರಿಸಲಾಗಿದೆ. ಬ್ರೌಸರ್ ಸೆಟ್ಟಿಂಗ್‌ನಲ್ಲಿ ಅನುಮತಿ ನೀಡಿ ಅಥವಾ ಮೆನು ಬಳಸಿ.',
      retry: 'ಸ್ಪಷ್ಟವಾಗಿ ಕೇಳಿಸಲಿಲ್ಲ. ಮತ್ತೆ ಹೇಳಿ ಅಥವಾ ಪುಟದ ಲಿಂಕ್ ಬಳಸಿ.',
      help: 'ಡ್ಯಾಶ್‌ಬೋರ್ಡ್, ಸಮಸ್ಯೆ ವರದಿ, ಸಮುದಾಯ, ಅಧಿಸೂಚನೆಗಳು ಅಥವಾ CF-000123 ಸ್ಥಿತಿ ಎಂದು ಹೇಳಿ.',
      submittedEmail: 'ಇಮೇಲ್ ಪಠ್ಯ ಗುರುತಿಸಲಾಗಿದೆ. ಪರಿಶೀಲಿಸಿ; ಪಾಸ್‌ವರ್ಡ್ ಅನ್ನು ಕೀಬೋರ್ಡ್‌ನಲ್ಲಿ ನಮೂದಿಸಿ.',
      emailPrompt: 'ಖಾಸಗಿ ದೂರುಗಳನ್ನು ನೋಡಲು ಲಾಗಿನ್ ಮಾಡಿ.',
      error: 'ವಿನಂತಿ ಪೂರ್ಣಗೊಳ್ಳಲಿಲ್ಲ. ಮತ್ತೆ ಪ್ರಯತ್ನಿಸಿ ಅಥವಾ ಪುಟದ ನಿಯಂತ್ರಣ ಬಳಸಿ.',
      route: '{page} ತೆರೆಯಲಾಗುತ್ತಿದೆ.',
      dept: '{category} ಸಮಸ್ಯೆಗಳು {department} ವಿಭಾಗಕ್ಕೆ ರವಾನೆಯಾಗುತ್ತವೆ. ಇದು ಡೆಮೊ ಮಾರ್ಗೀಕರಣ.',
      general: 'ಸ್ಥಳೀಯ ಸಮಸ್ಯೆಗಳನ್ನು ವರದಿ ಮಾಡಿ, ಪ್ರಗತಿಯನ್ನು ನೋಡಿ ಮತ್ತು ಸಾರ್ವಜನಿಕ ಕಾಮಗಾರಿ ಮಾಹಿತಿ ಪಡೆಯಲು Civic Fix ಬಳಸಿ.'
    }
  };
  const departments = [
    { terms: ['road', 'pothole', 'ರಸ್ತೆ', 'ಗುಂಡಿ', 'सड़क', 'गड्ढा'], category: 'Road', department: 'Roads and public works' },
    { terms: ['water', 'leak', 'ನೀರು', 'ಸೋರಿಕೆ', 'पानी', 'रिसाव'], category: 'Water', department: 'Water services' },
    { terms: ['garbage', 'waste', 'ಕಸ', 'कचरा'], category: 'Garbage', department: 'Sanitation' },
    { terms: ['drain', 'sewage', 'ಚರಂಡಿ', 'नाली'], category: 'Drainage', department: 'Sanitation' },
    { terms: ['light', 'streetlight', 'ದೀಪ', 'लाइट'], category: 'Street light', department: 'Electrical services' }
  ];

  document.addEventListener('DOMContentLoaded', initialize);

  function initialize() {
    const button = document.getElementById('global-voice-button');
    const status = document.getElementById('global-voice-status');
    if (!button || !status || !window.CivicVoice) return;
    let active = false;
    let currentLanguage = localStorage.getItem('civic-language') || 'en';
    const recognition = window.CivicVoice.createRecognition({
      onStart() {
        active = true;
        button.setAttribute('aria-pressed', 'true');
        setStatus(copy().listening);
      },
      onResult(transcript, isFinal) {
        if (!transcript) return;
        setStatus('Heard: ' + transcript);
        if (isFinal) {
          const focused = document.activeElement;
          const editable = focused && (
            focused.matches('textarea') ||
            (focused.matches('input') && !['password', 'checkbox', 'radio', 'file', 'submit', 'button'].includes(focused.type))
          );
          if (editable) {
            focused.value = transcript;
            focused.dispatchEvent(new Event('input', { bubbles: true }));
            setStatus('Text captured in the selected field. You can edit it before submitting.');
            if (window.location.pathname === '/voice') {
              const send = document.getElementById('send-response');
              if (send) focused.focus();
            }
            return;
          }
          handleCommand(transcript);
        }
      },
      onError(error) {
        const message = error === 'not-allowed' || error === 'service-not-allowed'
          ? copy().permission
          : error === 'no-speech' || error === 'audio-capture'
            ? copy().retry
            : copy().retry;
        setStatus(message, true);
      },
      onEnd() {
        active = false;
        button.setAttribute('aria-pressed', 'false');
      }
    });

    function copy() {
      return text[languageTags[currentLanguage]] || text.en;
    }

    function setStatus(message, isError) {
      status.hidden = false;
      status.textContent = message;
      status.classList.toggle('is-error', Boolean(isError));
    }

    function say(message) {
      if (!window.CivicVoice.speak(message, currentLanguage, {
        onStart: () => setStatus('Speaking…'),
        onEnd: () => setStatus(message)
      })) {
        setStatus(message + ' Text-to-speech is not available in this browser.');
      }
    }

    async function handleCommand(transcript) {
      const command = transcript.toLocaleLowerCase().trim();
      const reference = command.match(/cf[\s-]*\d+/i);
      const routes = [
        { terms: ['dashboard', 'home', 'डैशबोर्ड', 'होम', 'ಡ್ಯಾಶ್‌ಬೋರ್ಡ್', 'ಮುಖಪುಟ'], href: '/' , label: 'dashboard' },
        { terms: ['voice assistant', 'assistant', 'ವಾಯ್ಸ್ ಅಸಿಸ್ಟೆಂಟ್', 'वॉइस सहायक'], href: '/voice', label: 'voice assistant' },
        { terms: ['community', 'feed', 'समुदाय', 'ಸಮುದಾಯ'], href: '/community', label: 'community' },
        { terms: ['notification', 'notifications', 'सूचना', 'अधिसूचना', 'ಅಧಿಸೂಚನೆ'], href: '/notifications', label: 'notifications' },
        { terms: ['complaint', 'report', 'problem', 'शिकायत', 'समस्या', 'ದೂರು', 'ಸಮಸ್ಯೆ'], href: '/complaint', label: 'complaint form' },
        { terms: ['log in', 'login', 'लॉग इन', 'ಲಾಗಿನ್'], href: '/login', label: 'login' },
        { terms: ['register', 'create account', 'खाता बनाएँ', 'ನೋಂದಣಿ'], href: '/register', label: 'registration' }
      ];

      if (reference && (command.includes('track') || command.includes('status') || command.includes('progress') || command.includes('स्थिति') || command.includes('ಸ್ಥಿತಿ'))) {
        await track(reference[0]);
        return;
      }

      if ((command.includes('my complaint') || command.includes('my report') || command.includes('मेरी शिकायत') || command.includes('ನನ್ನ ದೂರು'))
          && (command.includes('status') || command.includes('track') || command.includes('progress') || command.includes('स्थिति') || command.includes('ಸ್ಥಿತಿ'))) {
        await trackMine();
        return;
      }

      if (command.includes('notification') && (command.includes('read') || command.includes('new') || command.includes('unread') || command.includes('मेरी') || command.includes('ನನ್ನ'))) {
        await readNotifications();
        return;
      }

      const department = departments.find((entry) => entry.terms.some((term) => command.includes(term)));
      if (department && (command.includes('department') || command.includes('which') || command.includes('who') || command.includes('विभाग') || command.includes('ಯಾವ'))) {
        const message = copy().dept.replace('{category}', department.category).replace('{department}', department.department);
        setStatus(message);
        say(message);
        return;
      }

      if (['help', 'commands', 'सहायता', 'मदद', 'ಸಹಾಯ'].some((term) => command.includes(term))) {
        setStatus(copy().help);
        say(copy().help);
        return;
      }
      if (['how does', 'what is civic', 'help me use', 'civic fix', 'कैसे', 'ಏನು'].some((term) => command.includes(term))) {
        setStatus(copy().general);
        say(copy().general);
        return;
      }

      const route = routes.find((entry) => entry.terms.some((term) => command.includes(term)));
      if (route) {
        const citizenOnly = route.href === '/complaint';
        const role = document.body.dataset.role;
        if (citizenOnly && role && role !== 'citizen') {
          say('Complaint reporting is available from the voice assistant for your account.');
          window.location.assign('/voice');
          return;
        }
        say(copy().route.replace('{page}', route.label));
        window.setTimeout(() => window.location.assign(route.href), 500);
        return;
      }

      if (handleAuthenticationTranscript(transcript)) return;
      setStatus(copy().help);
      say(copy().help);
    }

    async function track(reference) {
      if (document.body.dataset.authenticated !== 'true') {
        setStatus(copy().emailPrompt, true);
        say(copy().emailPrompt);
        return;
      }
      try {
        const url = '/api/complaints/track?reference=' + encodeURIComponent(reference.replace(/\s+/g, '-'));
        const response = await fetch(url, { credentials: 'same-origin' });
        const result = await response.json();
        if (!response.ok) throw new Error(result.error || copy().error);
        const message = result.reference + ': ' + result.status + '. ' + result.title + '. ' + result.village + ', ' + result.taluk + '.';
        setStatus(message);
        say(message);
      } catch (error) {
        setStatus(error.message || copy().error, true);
      }
    }

    async function trackMine() {
      if (document.body.dataset.authenticated !== 'true') {
        setStatus(copy().emailPrompt, true);
        say(copy().emailPrompt);
        return;
      }
      try {
        const response = await fetch('/api/complaints/mine', { credentials: 'same-origin' });
        const result = await response.json();
        if (!response.ok) throw new Error(result.error || copy().error);
        const reports = result.complaints.slice(0, 5);
        const message = reports.length
          ? reports.map((item) => item.reference + ': ' + item.status + ', ' + item.title + ', ' + item.village + '.').join(' ')
          : 'There are no reports linked to your account yet.';
        setStatus(message);
        say(message);
      } catch (error) {
        setStatus(error.message || copy().error, true);
      }
    }

    async function readNotifications() {
      if (document.body.dataset.authenticated !== 'true') {
        setStatus(copy().emailPrompt, true);
        say(copy().emailPrompt);
        return;
      }
      try {
        const response = await fetch('/api/notifications', { credentials: 'same-origin' });
        const result = await response.json();
        if (!response.ok) throw new Error(result.error || copy().error);
        const messages = result.notifications.slice(0, 3).map((item) => item.message);
        const message = result.unread
          ? 'You have ' + result.unread + ' unread notifications. ' + messages.join(' ')
          : 'You have no unread notifications. ' + messages.join(' ');
        setStatus(message);
        say(message);
      } catch (error) {
        setStatus(error.message || copy().error, true);
      }
    }

    function handleAuthenticationTranscript(transcript) {
      const path = window.location.pathname;
      if (path !== '/login' && path !== '/register') return false;
      const form = document.querySelector('.auth-card form');
      if (!form) return false;
      const focused = document.activeElement;
      let field = focused && form.contains(focused) && focused.matches('input:not([type="password"])')
        ? focused
        : form.querySelector('input[type="email"]');
      if (!field) return false;
      let value = transcript.trim();
      if (field.type === 'email') {
        value = value.replace(/^(my email is|email is|email)\s*/i, '')
          .replace(/\s+at\s+/gi, '@').replace(/\s+dot\s+/gi, '.').replace(/\s+/g, '');
      }
      field.value = value;
      field.dispatchEvent(new Event('input', { bubbles: true }));
      setStatus(copy().submittedEmail);
      say(copy().submittedEmail);
      return true;
    }

    button.addEventListener('click', () => {
      if (active && recognition) {
        recognition.stop();
        return;
      }
      if (!recognition) {
        setStatus(copy().unsupported, true);
        return;
      }
      currentLanguage = localStorage.getItem('civic-language') || currentLanguage;
      try {
        recognition.start(currentLanguage);
      } catch (error) {
        setStatus(copy().retry + ' ' + error.message, true);
      }
    });
    window.addEventListener('civic-language-change', (event) => {
      currentLanguage = event.detail.language;
    });
  }
})();
