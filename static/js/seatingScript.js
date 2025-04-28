const seatingCount = document.getElementById('selectedCount');
const submitButton = document.getElementById('bookingButton');
const eventId = window.location.href.split('/')[4];
const timeday = document.getElementById('timeday').innerHTML;

// Function that gets called when the site is loaded to give all the seats that are booked in the database the class booked
$.ajax({
  url: window.location.href.split('?')[0] + "get-seats/",
  method: "GET",
  dataType: "json",
  data: { time: timeday },
  success: function(response) {
      $.each(response.data, function(index, item) {
          console.log("1");
          document.getElementById(item.row).getElementsByClassName('seat')[item.number - 1].classList.add('booked');
      });
  },
  error: function(xhr, status, error) {
      console.error("AJAX Error: " + status + error);
  }
});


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


function updateSelectedCount() {
  let selectedSeats = document.getElementsByClassName('selected');
  if (selectedSeats.length > 0) {
    seatingCount.innerHTML = "Currently " + selectedSeats.length + " Seats selected.";
    submitButton.disabled = false;
    let total = parseFloat(document.getElementById('price').innerHTML.split('€')[0]) * selectedSeats.length
    document.getElementById('total').innerHTML = "Current Total: " + total.toFixed(2) + "€";
  } else {
    seatingCount.innerHTML = "";
    submitButton.disabled = true;
    document.getElementById('total').innerHTML = "Current Total: 0.00€";
  }

}

function addToCart() {
  let selectedSeats = document.getElementsByClassName('selected');
  let seatData = { seats: []};
  // loop to populate json with selected seats
  for (let i = 0; i < selectedSeats.length; i++) {
    seatData.seats.push({
      row: selectedSeats[i].parentNode.getAttribute('id'),
      number: [ ...selectedSeats[i].parentNode.getElementsByClassName('seat')].indexOf(selectedSeats[i]) + 1
    })
  }
  // Ajax function to send the post request to django route
  $.ajax({
    url: "/cart/add_to_cart/" + eventId + "/",
    method: "POST",
    dataType: "json",
    data: JSON.stringify({ seats_in: seatData, time_in: timeday }),
    headers: {
      "X-CSRFToken": getCSRFToken()
    },
    success: function(response) {
      alert(response.message);
      if (response.redirect_url) {
        window.location.href = "/cart/"
      }
    },
    error: function(xhr, status, error) {
        console.error("AJAX Error: " + status + error);
    }
  });
}
// function to get csrf token for django function
function getCSRFToken() {
  return document.cookie.split("; ")
      .find(row => row.startsWith("csrftoken="))
      ?.split("=")[1];
}
