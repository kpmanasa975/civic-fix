document.addEventListener('DOMContentLoaded', () => {
  const feedback = document.getElementById('community-feedback');
  const compose = document.getElementById('community-post-form');

  function showMessage(message) {
    if (feedback) feedback.textContent = message;
  }

  async function readResponse(response) {
    const result = await response.json();
    if (!response.ok) throw new Error(result.error || 'The request could not be completed.');
    return result;
  }

  document.querySelectorAll('[data-like-url]').forEach((button) => {
    button.addEventListener('click', async () => {
      button.disabled = true;
      try {
        const result = await readResponse(await fetch(button.dataset.likeUrl, {
          method: 'POST',
          credentials: 'same-origin'
        }));
        button.classList.toggle('is-liked', result.liked);
        button.setAttribute('aria-pressed', String(result.liked));
        button.querySelector('.like-label').textContent = result.liked ? 'Liked' : 'Like';
        button.closest('.community-post-actions').querySelector('[data-like-count]').textContent =
          result.count + (result.count === 1 ? ' like' : ' likes');
      } catch (error) {
        showMessage(error.message);
      } finally {
        button.disabled = false;
      }
    });
  });

  document.querySelectorAll('.community-comment-form').forEach((form) => {
    form.addEventListener('submit', async (event) => {
      event.preventDefault();
      const button = form.querySelector('button');
      button.disabled = true;
      try {
        const result = await readResponse(await fetch(form.action, {
          method: 'POST',
          body: new FormData(form),
          credentials: 'same-origin'
        }));
        const comment = document.createElement('p');
        comment.className = 'community-comment';
        const author = document.createElement('strong');
        author.textContent = result.author;
        const timestamp = document.createElement('time');
        timestamp.textContent = result.created;
        comment.append(author, document.createTextNode(' ' + result.body + ' '), timestamp);
        form.before(comment);
        form.reset();
        showMessage('Comment added.');
      } catch (error) {
        showMessage(error.message);
      } finally {
        button.disabled = false;
      }
    });
  });

  if (compose) {
    compose.addEventListener('submit', async (event) => {
      event.preventDefault();
      const button = compose.querySelector('button[type="submit"]');
      button.disabled = true;
      showMessage('Publishing…');
      try {
        const result = await readResponse(await fetch(compose.action, {
          method: 'POST',
          body: new FormData(compose),
          credentials: 'same-origin'
        }));
        showMessage(result.message + ' Refreshing the feed.');
        window.location.reload();
      } catch (error) {
        showMessage(error.message);
        button.disabled = false;
      }
    });
  }
});
