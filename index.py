<!DOCTYPE html><html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>StayEasy - Hotel Booking</title>
    <link rel="stylesheet" href="style.css">
</head>
<body><header>
    <h1>StayEasy 🏨</h1>
    <nav>
        <a href="#home">Home</a>
        <a href="#hotels">Hotels</a>
        <a href="#booking">Booking</a>
        <a href="#contact">Contact</a>
    </nav>
</header>

<section class="hero" id="home">
    <h2>Find Your Perfect Stay</h2>
    <p>Book your favourite hotel at the best price.</p>
    <a href="#hotels" class="btn">Explore Hotels</a>
</section>

<section class="hotels" id="hotels">
    <h2>Popular Hotels</h2>

    <div class="hotel-container">

        <div class="hotel-card">
            <img src="https://images.unsplash.com/photo-1566073771259-6a8506099945?w=600" alt="Luxury Hotel">
            <h3>Mountain View Hotel</h3>
            <p>Location: Mussoorie</p>
            <p>Price: ₹2500 / Night</p>
            <button onclick="bookHotel('Mountain View Hotel',2500)">Book Now</button>
        </div>

        <div class="hotel-card">
            <img src="https://images.unsplash.com/photo-1542314831-068cd1dbfeeb?w=600" alt="Luxury Resort">
            <h3>Royal Palace Hotel</h3>
            <p>Location: Dehradun</p>
            <p>Price: ₹3000 / Night</p>
            <button onclick="bookHotel('Royal Palace Hotel',3000)">Book Now</button>
        </div>

        <div class="hotel-card">
            <img src="https://images.unsplash.com/photo-1571896349842-33c89424de2d?w=600" alt="Swimming Pool Hotel">
            <h3>Green Valley Resort</h3>
            <p>Location: Rishikesh</p>
            <p>Price: ₹2000 / Night</p>
            <button onclick="bookHotel('Green Valley Resort',2000)">Book Now</button>
        </div>

    </div>
</section>

<section class="booking" id="booking">
    <h2>Hotel Booking Form</h2>

    <form id="bookingForm">
        <input type="text" id="name" placeholder="Enter Your Name" required>
        <input type="email" id="email" placeholder="Enter Your Email" required>

        <input type="text" id="hotel" placeholder="Hotel Name" readonly required>

        <label>Check-in Date</label>
        <input type="date" id="checkin" required>

        <label>Check-out Date</label>
        <input type="date" id="checkout" required>

        <input type="number" id="price" placeholder="Price Per Night" readonly>

        <button type="submit">Confirm Booking</button>
    </form>

    <div id="result"></div>
</section>

<footer id="contact">
    <h3>StayEasy 🏨</h3>
    <p>Contact: stayeasy@example.com</p>
    <p>© 2026 StayEasy. All Rights Reserved.</p>
</footer>

<script src="script.js"></script>

</body>
</html>
