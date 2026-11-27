
<script setup>
import { ref } from 'vue'

const title = ref('YOUR GAME.')
const subtitle = ref('YOUR TEAM.')
const description = ref(
  'Find your perfect pitch, connect with players, and create unforgettable football moments.'
)
</script>

<template>
  <section class="hero-section">
    <div class="hero-overlay"></div>

    <div class="container hero-container">

      <!-- Hero Content -->
      <div class="hero-content">

        <div class="hero-badge">
          <span class="live-dot"></span>
          THE GAME STARTS HERE
        </div>

        <h1>
          {{ title }} <br>
          {{ subtitle }} <br>
          <span>YOUR MOMENT.</span>
        </h1>

        <p>{{ description }}</p>

        <div class="hero-buttons">
          <RouterLink to="/pitches" class="btn-primary">
            Explore Pitches
            <i class="bi bi-arrow-right"></i>
          </RouterLink>

          <RouterLink to="/matches" class="btn-secondary">
            Find a Match
            <i class="bi bi-play-circle"></i>
          </RouterLink>
        </div>

        <div class="hero-note">
          <i class="bi bi-shield-check"></i>
          Book pitches. Build teams. Play together.
        </div>

      </div>

    </div>
  </section>
</template>

<style scoped>
/* HERO SECTION */

.hero-section {
  position: relative;
  min-height: 750px;
  display: flex;
  align-items: center;
  overflow: hidden;

  background:
    linear-gradient(
      90deg,
      #101810 0%,
      rgba(16, 24, 16, 0.95) 25%,
      rgba(16, 24, 16, 0.65) 50%,
      rgba(16, 24, 16, 0.1) 100%
    ),
    url(D:\$RECYCLE.BIN\S-1-5-21-777417511-4222949040-2479375091-1001\$RR5MLQ9\yalla-match\src\assets\images\images\ronaldo.png)
    right bottom / auto 100% no-repeat;

  background-color: #101810;
}

/* OVERLAY */

.hero-overlay {
  position: absolute;
  inset: 0;

  background:
    linear-gradient(
      0deg,
      #101810 0%,
      transparent 35%
    );
}

/* CONTAINER */

.hero-container {
  position: relative;
  z-index: 2;

  display: flex;
  align-items: center;

  min-height: 750px;
}

/* CONTENT */

.hero-content {
  width: 60%;
  padding-top: 50px;

  position: relative;
  z-index: 3;
}

.hero-badge {
  display: inline-flex;
  align-items: center;
  gap: 10px;

  padding: 10px 16px;

  border: 1px solid rgba(57, 211, 83, 0.4);
  border-radius: 30px;

  color: var(--primary-color);
  font-size: 11px;
  letter-spacing: 2px;

  margin-bottom: 25px;
}

.live-dot {
  width: 7px;
  height: 7px;

  background: var(--primary-color);
  border-radius: 50%;

  box-shadow: 0 0 10px var(--primary-color);
}

.hero-content h1 {
  font-size: clamp(48px, 6vw, 78px);
  font-weight: 900;
  line-height: 1.1;
  letter-spacing: -3px;

  color: white;

  margin-bottom: 25px;
}

.hero-content h1 span {
  color: var(--primary-color);
}

.hero-content p {
  max-width: 470px;

  color: var(--text-secondary);
  font-size: 16px;
  line-height: 1.9;

  margin-bottom: 30px;
}

/* BUTTONS */

.hero-buttons {
  display: flex;
  align-items: center;
  gap: 15px;
  flex-wrap: wrap;
}

.btn-primary,
.btn-secondary {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 12px;

  padding: 15px 24px;

  border-radius: var(--radius-sm);
  text-decoration: none;

  font-size: 14px;
  font-weight: 700;

  transition: var(--transition-normal);
}

.btn-primary {
  background: var(--primary-color);
  color: #101810;
}

.btn-primary:hover {
  background: var(--primary-hover);
  transform: translateY(-3px);
}

.btn-secondary {
  color: white;
  border: 1px solid var(--border-color);
}

.btn-secondary:hover {
  border-color: var(--primary-color);
  color: var(--primary-color);
}

/* NOTE */

.hero-note {
  display: flex;
  align-items: center;
  gap: 10px;

  color: var(--text-secondary);
  font-size: 13px;

  margin-top: 35px;
}

.hero-note i {
  color: var(--primary-color);
  font-size: 18px;
}

/* RESPONSIVE */

@media (max-width: 992px) {
  .hero-section {
    background-position: right bottom;
    background-size: auto 85%;
  }

  .hero-content {
    width: 75%;
  }
}

@media (max-width: 768px) {
  .hero-section,
  .hero-container {
    min-height: 800px;
  }

  .hero-section {
    background-size: auto 55%;
    background-position: right bottom;

    background-image:
      linear-gradient(
        90deg,
        rgba(16, 24, 16, 0.95),
        rgba(16, 24, 16, 0.45)
      ),
      url(D:\$RECYCLE.BIN\S-1-5-21-777417511-4222949040-2479375091-1001\$RR5MLQ9\yalla-match\src\assets\images\images\ronaldo.png);
  }

  .hero-content {
    width: 100%;
    padding-top: 80px;
  }

  .hero-content h1 {
    font-size: 48px;
  }
}

@media (max-width: 480px) {
  .hero-content h1 {
    font-size: 38px;
    letter-spacing: -2px;
  }

  .hero-content p {
    font-size: 14px;
  }

  .hero-buttons {
    flex-direction: column;
    align-items: stretch;
  }

  .hero-buttons a {
    width: 100%;
  }
}
</style>
