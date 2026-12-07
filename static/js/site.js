document.addEventListener("DOMContentLoaded", () => {
  const menuToggle = document.querySelector(".menu-toggle");
  const navigation = document.querySelector(".nav-links");

  if (menuToggle && navigation) {
    menuToggle.addEventListener("click", () => {
      const isOpen = navigation.classList.toggle("open");
      menuToggle.setAttribute("aria-expanded", String(isOpen));
    });
  }

  const slidesElement = document.getElementById("hero-slide-data");
  const hero = document.querySelector(".hero");
  if (!slidesElement || !hero) return;

  const slides = JSON.parse(slidesElement.textContent);
  const eyebrow = hero.querySelector(".hero-eyebrow");
  const title = hero.querySelector(".hero-title-main");
  const accent = hero.querySelector(".hero-title-accent");
  const description = hero.querySelector(".hero-text");
  const note = hero.querySelector(".hero-note-text");
  const number = hero.querySelector(".hero-slide-number");
  const dots = [...hero.querySelectorAll(".hero-dots button")];

  dots.forEach((dot, index) => {
    dot.addEventListener("click", () => {
      const slide = slides[index];
      eyebrow.textContent = slide.eyebrow;
      title.textContent = slide.title;
      accent.textContent = slide.accent;
      description.textContent = slide.description;
      note.textContent = slide.note;
      number.textContent = String(index + 1).padStart(2, "0");
      dots.forEach((item, dotIndex) => {
        const selected = dotIndex === index;
        item.classList.toggle("selected", selected);
        item.setAttribute("aria-pressed", String(selected));
      });
    });
  });
});
