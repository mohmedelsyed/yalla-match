
<script setup>
const currentYear = new Date().getFullYear()
</script>

<template>
  <footer class="footer-section">
    <div class="container">

      <div class="row g-5 footer-main">

        <!-- Brand -->
        <div class="col-lg-4 col-md-6">
          <RouterLink to="/" class="footer-logo">
            <span class="logo-icon">
              <i class="bi bi-dribbble"></i>
            </span>
            YALLA <span>MATCH</span>
          </RouterLink>

          <p class="footer-description">
            Your game, your team, your moment.
            Find football pitches, connect with players,
            and create unforgettable football experiences.
          </p>

          <div class="social-links">
            <a href="#" aria-label="Facebook">
              <i class="bi bi-facebook"></i>
            </a>
            <a href="#" aria-label="Instagram">
              <i class="bi bi-instagram"></i>
            </a>
            <a href="#" aria-label="Twitter">
              <i class="bi bi-twitter-x"></i>
            </a>
        
          </div>
        </div>

        <!-- Quick Links -->
        <div class="col-lg-2 col-md-6">
          <h4>Quick Links</h4>
          <ul>
            <li><RouterLink to="/">Home</RouterLink></li>
            <li><RouterLink to="/pitches">Find Pitches</RouterLink></li>
            <li><RouterLink to="/matches">Matches</RouterLink></li>
            <li><RouterLink to="/profile">My Profile</RouterLink></li>
          </ul>
        </div>

        <!-- Explore -->
        <div class="col-lg-3 col-md-6">
          <h4>Explore</h4>
          <ul>
            <li><RouterLink to="/matches/create">Create a Match</RouterLink></li>
            <li><RouterLink to="/my-bookings">My Bookings</RouterLink></li>
            <li><RouterLink to="/register">Join Yalla Match</RouterLink></li>
            <li><RouterLink to="/login">Sign In</RouterLink></li>
          </ul>
        </div>

        <!-- Contact -->
        <div class="col-lg-3 col-md-6">
          <h4>Get In Touch</h4>

          <div class="contact-item">
            <i class="bi bi-geo-alt-fill"></i>
            <span>Egypt</span>
          </div>

          <div class="contact-item">
            <i class="bi bi-envelope-fill"></i>
            <span>support@yallamatch.com</span>
          </div>

          <div class="contact-item">
            <i class="bi bi-clock-fill"></i>
            <span>Available 24/7</span>
          </div>
        </div>

      </div>

      <!-- Bottom Footer -->
      <div class="footer-bottom">
        <p>
          © {{ currentYear }} Yalla Match.
          All rights reserved.
        </p>

        <p>
          Made with <i class="bi bi-heart-fill"></i> for Football Lovers
        </p>
      </div>

    </div>
  </footer>
</template>

<style scoped>
.footer-section {
  background: #0B110D;
  padding: 75px 0 0;
  border-top: 1px solid #354438;
}

.footer-main {
  padding-bottom: 55px;
}

.footer-logo {
  display: inline-flex;
  align-items: center;
  gap: 9px;
  color: #fff;
  text-decoration: none;
  font-size: 22px;
  font-weight: 900;
  letter-spacing: 1px;
  margin-bottom: 22px;
}

.footer-logo span:last-child {
  color: #39D353;
}

.logo-icon {
  color: #39D353;
  font-size: 27px;
}

.footer-description {
  color: #A7B3A8;
  font-size: 13px;
  line-height: 1.9;
  max-width: 330px;
  margin-bottom: 25px;
}

.footer-section h4 {
  color: #fff;
  font-size: 16px;
  font-weight: 800;
  margin-bottom: 25px;
}

.footer-section ul {
  list-style: none;
  padding: 0;
  margin: 0;
}

.footer-section ul li {
  margin-bottom: 15px;
}

.footer-section ul a {
  color: #A7B3A8;
  font-size: 13px;
  text-decoration: none;
  transition: 0.3s ease;
}

.footer-section ul a:hover {
  color: #39D353;
  padding-left: 5px;
}

.social-links {
  display: flex;
  gap: 10px;
}

.social-links a {
  width: 38px;
  height: 38px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: #1C261F;
  border: 1px solid #354438;
  border-radius: 9px;
  color: #A7B3A8;
  text-decoration: none;
  transition: 0.3s ease;
}

.social-links a:hover {
  background: #39D353;
  color: #101810;
  border-color: #39D353;
  transform: translateY(-4px);
}

.contact-item {
  display: flex;
  align-items: flex-start;
  gap: 12px;
  color: #A7B3A8;
  font-size: 12px;
  margin-bottom: 19px;
}

.contact-item i {
  color: #39D353;
  font-size: 16px;
}

.footer-bottom {
  min-height: 75px;
  border-top: 1px solid #354438;
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 15px;
}

.footer-bottom p {
  color: #758278;
  font-size: 12px;
  margin: 0;
}

.footer-bottom i {
  color: #39D353;
  font-size: 11px;
}

@media (max-width: 768px) {
  .footer-section {
    padding-top: 55px;
  }

  .footer-bottom {
    padding: 22px 0;
    flex-direction: column;
    text-align: center;
  }
}
</style>
