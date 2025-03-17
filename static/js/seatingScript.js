document.addEventListener("DOMContentLoaded", () => {
  
  const container = document.querySelector('.seatingContainer');
  
  if (container) {
    container.addEventListener('click', e => {
      if (
        e.target.classList.contains('seat') &&
        !e.target.classList.contains('booked')
      ) {
        e.target.classList.toggle('selected');
      }
    });
  } else {
    console.error("Element with class 'container' not found.");
  }
});
