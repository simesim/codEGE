/* Реакции мышонка YesCoding на этапы тренировки. Анимации не влияют на проверку кода. */
export const MASCOT_REACTIONS = Object.freeze({
  idle: { text: 'Можно начинать.', image: 'mouse-head.gif', still: 'mouse-head.png' },
  loading: { text: 'Загружаем Python. Пока можно писать код.', image: 'mouse-writing.gif', still: 'mouse-writing.png' },
  ready: { text: 'Готов проверить твой код.', image: 'mouse-head.gif', still: 'mouse-head.png' },
  hint: { text: 'Подсказка открыта. Попробуй продолжить самостоятельно.', image: 'mouse-writing.gif', still: 'mouse-writing.png' },
  checking: { text: 'Проверяю решение…', image: 'mouse-writing.gif', still: 'mouse-writing.png' },
  error: { text: 'Проверь результаты в консоли и попробуй ещё раз.', image: 'mouse-writing.gif', still: 'mouse-writing.png' },
  unavailable: { text: 'Python не загрузился. Написанный код остаётся в редакторе.', image: 'mouse-head.gif', still: 'mouse-head.png' },
  success: { text: 'Отлично! Все тесты пройдены.', image: 'mouse-heart.gif', still: 'mouse-heart.png' }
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
