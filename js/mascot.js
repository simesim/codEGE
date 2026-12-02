/* Реакции бульдога Джуза YesCoding на этапы тренировки. Анимации не влияют на проверку кода. */
export const MASCOT_REACTIONS = Object.freeze({
  idle: { text: 'Можно начинать.', image: 'juz-head.gif', still: 'juz-head.png' },
  loading: { text: 'Загружаем Python. Пока можно писать код.', image: 'juz-writing.gif', still: 'juz-writing.png' },
  ready: { text: 'Готов проверить твой код.', image: 'juz-head.gif', still: 'juz-head.png' },
  hint: { text: 'Подсказка открыта. Попробуй продолжить самостоятельно.', image: 'juz-writing.gif', still: 'juz-writing.png' },
  checking: { text: 'Проверяю решение…', image: 'juz-writing.gif', still: 'juz-writing.png' },
  error: { text: 'Проверь результаты в консоли и попробуй ещё раз.', image: 'juz-writing.gif', still: 'juz-writing.png' },
  unavailable: { text: 'Python не загрузился. Написанный код остаётся в редакторе.', image: 'juz-head.gif', still: 'juz-head.png' },
  success: { text: 'Отлично! Все тесты пройдены.', image: 'juz-heart.gif', still: 'juz-heart.png' }
});
export function mountMascot(host) {
  const image = host.querySelector('img');
  const message = host.querySelector('[data-mascot-message]');
  const motion = window.matchMedia('(prefers-reduced-motion: reduce)');
  let state = 'idle';
  function render() {
    const reaction = MASCOT_REACTIONS[state];
    const file = motion.matches ? reaction.still : reaction.image;
    const url = new URL(`../assets/mascot/${file}`, import.meta.url).href;
    if (image.src !== url) image.src = url;
    host.dataset.state = state;
    message.textContent = reaction.text;
  }
  motion.addEventListener?.('change', render);
  render();
  return { set(next) { if (!Object.hasOwn(MASCOT_REACTIONS, next)) throw new Error('Неизвестная реакция'); state = next; render(); }, get state() { return state; } };
}
