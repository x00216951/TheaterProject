const seatingCount = document.getElementById('selectedCount');
const submitButton = document.getElementById('bookingButton')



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
      updateSelectedCount();
    });

  } else {
    console.error("Element with class 'container' not found.");
  }
});

function updateSelectedCount() {
  let selectedSeats = document.getElementsByClassName('selected');
  if (selectedSeats.length > 0) {
    seatingCount.innerHTML = "Currently " + selectedSeats.length + " Seats selected.";
    submitButton.disabled = false;
  } else {
    seatingCount.innerHTML = "";
    submitButton.disabled = true;
  }

}