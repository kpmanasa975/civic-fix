(function () {
  const languageTags = { en: 'en-IN', hi: 'hi-IN', kn: 'kn-IN' };
  const Recognition = window.SpeechRecognition || window.webkitSpeechRecognition;

  function recognitionAvailable() {
    return Boolean(Recognition);
  }

  function createRecognition(handlers) {
    if (!Recognition) return null;
    const recognizer = new Recognition();
    recognizer.interimResults = true;
    recognizer.continuous = false;
    recognizer.onstart = () => handlers.onStart && handlers.onStart();
    recognizer.onresult = (event) => {
      let transcript = '';
      let confidenceTotal = 0;
      let confidenceCount = 0;
      let final = false;
      for (let index = event.resultIndex; index < event.results.length; index += 1) {
        const result = event.results[index];
        transcript += result[0].transcript;
        if (result.isFinal) final = true;
        if (typeof result[0].confidence === 'number') {
          confidenceTotal += result[0].confidence;
          confidenceCount += 1;
        }
      }
      handlers.onResult && handlers.onResult(
        transcript.trim(),
        final,
        confidenceCount ? confidenceTotal / confidenceCount : null
      );
    };
    recognizer.onerror = (event) => handlers.onError && handlers.onError(event.error);
    recognizer.onend = () => handlers.onEnd && handlers.onEnd();
    return {
      start(language) {
        recognizer.lang = languageTags[language] || language || languageTags.en;
        recognizer.start();
      },
      stop() {
        recognizer.stop();
      }
    };
  }

  function speak(content, language, handlers) {
    if (!('speechSynthesis' in window) || !('SpeechSynthesisUtterance' in window)) return false;
    const callbacks = handlers || {};
    window.speechSynthesis.cancel();
    const utterance = new SpeechSynthesisUtterance(content);
    utterance.lang = languageTags[language] || languageTags.en;
    const voices = window.speechSynthesis.getVoices();
    const voice = voices.find((item) => item.lang.toLowerCase() === utterance.lang.toLowerCase())
      || voices.find((item) => item.lang.toLowerCase().startsWith(language || 'en'));
    if (voice) utterance.voice = voice;
    utterance.onstart = () => callbacks.onStart && callbacks.onStart();
    utterance.onend = () => callbacks.onEnd && callbacks.onEnd();
    utterance.onerror = () => callbacks.onError && callbacks.onError();
    window.speechSynthesis.speak(utterance);
    return true;
  }

  window.CivicVoice = {
    recognitionAvailable,
    createRecognition,
    speak,
    stopSpeaking() {
      if ('speechSynthesis' in window) window.speechSynthesis.cancel();
    },
    languageTag(language) {
      return languageTags[language] || languageTags.en;
    }
  };
})();
