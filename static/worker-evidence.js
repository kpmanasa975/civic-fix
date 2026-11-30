document.addEventListener('DOMContentLoaded', () => {
  const form = document.getElementById('worker-evidence-form');
  if (!form) return;

  const beforeInput = form.elements.namedItem('before_img');
  const afterInput = form.elements.namedItem('after_img');
  const status = document.getElementById('evidence-upload-status');
  const progress = document.getElementById('evidence-upload-progress');
  const submitButton = document.getElementById('evidence-submit');
  const maxFileSize = 5 * 1024 * 1024;
  const maxTotalSize = 7 * 1024 * 1024;
  const allowedExtensions = new Set(['.jpg', '.jpeg', '.png', '.webp']);
  const allowedTypes = new Set(['image/jpeg', 'image/png', 'image/webp']);
  const previewUrls = new Map();

  function updatePreview(input) {
    const preview = form.querySelector('[data-preview-for="' + input.name + '"]');
    const previousUrl = previewUrls.get(input.name);
    if (previousUrl) URL.revokeObjectURL(previousUrl);
    previewUrls.delete(input.name);
    preview.replaceChildren();

    const file = input.files[0];
    if (!file) return;
    const extension = file.name.slice(file.name.lastIndexOf('.')).toLowerCase();
    if (!allowedExtensions.has(extension) || file.size > maxFileSize) return;
    if (file.type && !allowedTypes.has(file.type)) return;

    const url = URL.createObjectURL(file);
    previewUrls.set(input.name, url);
    const figure = document.createElement('figure');
    const caption = document.createElement('figcaption');
    caption.textContent = input.name === 'after_img' ? 'After photo preview' : 'Before photo preview';
    const image = document.createElement('img');
    image.src = url;
    image.alt = caption.textContent;
    figure.append(caption, image);
    preview.append(figure);
  }

  function validateFiles() {
    const files = [];
    for (const input of [beforeInput, afterInput]) {
      input.setCustomValidity('');
      const file = input.files[0];
      if (!file) continue;
      const extension = file.name.slice(file.name.lastIndexOf('.')).toLowerCase();
      if (!allowedExtensions.has(extension) || (file.type && !allowedTypes.has(file.type))) {
        input.setCustomValidity('Choose a JPG, JPEG, PNG, or WEBP image.');
      } else if (file.size === 0 || file.size > maxFileSize) {
        input.setCustomValidity('Each work photo must be between 1 byte and 5 MB.');
      }
      if (input.validationMessage) return input.validationMessage;
      files.push(file);
    }
    if (files.reduce((total, file) => total + file.size, 0) > maxTotalSize) {
      afterInput.setCustomValidity('The combined work photos must be 7 MB or smaller.');
      return afterInput.validationMessage;
    }
    return '';
  }

  [beforeInput, afterInput].forEach((input) => {
    input.addEventListener('change', () => {
      updatePreview(input);
      status.textContent = validateFiles();
    });
  });

  form.addEventListener('submit', (event) => {
    event.preventDefault();
    const validationMessage = validateFiles();
    if (validationMessage || !form.reportValidity()) {
      if (validationMessage) status.textContent = validationMessage;
      return;
    }

    submitButton.disabled = true;
    form.setAttribute('aria-busy', 'true');
    progress.hidden = false;
    progress.value = 0;
    status.textContent = 'Uploading work photos…';

    const request = new XMLHttpRequest();
    request.open('POST', form.action);
    request.responseType = 'json';
    request.setRequestHeader('Accept', 'application/json');
    request.setRequestHeader('X-Requested-With', 'XMLHttpRequest');
    request.upload.addEventListener('progress', (uploadEvent) => {
      if (!uploadEvent.lengthComputable) return;
      progress.value = Math.round((uploadEvent.loaded / uploadEvent.total) * 100);
      status.textContent = 'Uploading work photos: ' + progress.value + '%.';
    });
    request.upload.addEventListener('load', () => {
      status.textContent = 'Photos uploaded. Verifying and saving the work update…';
    });
    request.addEventListener('load', () => {
      const result = request.response || {};
      if (request.status < 200 || request.status >= 300) {
        status.textContent = result.error
          || (request.status === 413 ? 'The upload is too large. Choose smaller photos.' : 'The work update could not be saved.');
        submitButton.disabled = false;
        form.removeAttribute('aria-busy');
        return;
      }
      status.textContent = result.message || 'Work update saved. Opening the complaint…';
      window.location.assign(result.redirect_url || window.location.href);
    });
    request.addEventListener('error', () => {
      status.textContent = 'Upload failed because the server could not be reached. Check the connection and retry.';
      submitButton.disabled = false;
      form.removeAttribute('aria-busy');
    });
    request.addEventListener('abort', () => {
      status.textContent = 'Upload cancelled.';
      submitButton.disabled = false;
      form.removeAttribute('aria-busy');
    });
    request.send(new FormData(form));
  });

  window.addEventListener('pagehide', () => {
    previewUrls.forEach((url) => URL.revokeObjectURL(url));
  });
});
