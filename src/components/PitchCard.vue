
<script setup>
defineProps({
  pitch: {
    type: Object,
    required: true
  }
})
</script>

<template>
  <div class="pitch-card">

    <!-- Pitch Image -->
    <div class="pitch-image">
      <img :src="pitch.image" :alt="pitch.name">

      <span class="pitch-rating">
        <i class="bi bi-star-fill"></i>
        {{ pitch.rating }}
      </span>

      <span class="pitch-badge">FEATURED</span>
    </div>

    <!-- Pitch Info -->
    <div class="pitch-content">

      <div class="pitch-location">
        <i class="bi bi-geo-alt-fill"></i>
        {{ pitch.location }}
      </div>

      <h3>{{ pitch.name }}</h3>

      <div class="pitch-footer">
        <div class="pitch-price">
          <span>Starting from</span>
          <strong>{{ pitch.price }} EGP</strong>
          <small>/ hour</small>
        </div>

        <RouterLink
          :to="`/pitches/${pitch.id}`"
          class="details-btn"
        >
          View Details
          <i class="bi bi-arrow-up-right"></i>
        </RouterLink>
      </div>

    </div>

  </div>
</template>

<style scoped>
.pitch-card {
  height: 100%;
  background: #1C261F;
  border: 1px solid #354438;
  border-radius: 16px;
  overflow: hidden;
  transition: 0.35s ease;
}

.pitch-card:hover {
  transform: translateY(-8px);
  border-color: #39D353;
  box-shadow: 0 15px 35px rgba(0, 0, 0, 0.3);
}

/* IMAGE */

.pitch-image {
  height: 220px;
  position: relative;
  overflow: hidden;
}

.pitch-image img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: 0.5s ease;
}

.pitch-card:hover .pitch-image img {
  transform: scale(1.08);
}

.pitch-rating {
  position: absolute;
  top: 15px;
  right: 15px;
  background: rgba(16, 24, 16, 0.9);
  color: #fff;
  padding: 7px 11px;
  border-radius: 8px;
  font-size: 13px;
}

.pitch-rating i {
  color: #FFD43B;
  margin-right: 4px;
}

.pitch-badge {
  position: absolute;
  top: 15px;
  left: 15px;
  background: #39D353;
  color: #101810;
  padding: 6px 10px;
  border-radius: 6px;
  font-size: 10px;
  font-weight: 800;
  letter-spacing: 1px;
}

/* CONTENT */

.pitch-content {
  padding: 22px;
}

.pitch-location {
  color: #A7B3A8;
  font-size: 12px;
  margin-bottom: 10px;
}

.pitch-location i {
  color: #39D353;
  margin-right: 5px;
}

.pitch-content h3 {
  color: #fff;
  font-size: 20px;
  font-weight: 800;
  margin-bottom: 22px;
}

.pitch-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 10px;
  border-top: 1px solid #354438;
  padding-top: 18px;
}

.pitch-price {
  display: flex;
  flex-direction: column;
}

.pitch-price span {
  color: #758278;
  font-size: 11px;
}

.pitch-price strong {
  color: #39D353;
  font-size: 18px;
  font-weight: 800;
}

.pitch-price small {
  color: #A7B3A8;
  font-size: 11px;
}

.details-btn {
  display: inline-flex;
  align-items: center;
  gap: 7px;
  background: #39D353;
  color: #101810;
  padding: 11px 13px;
  border-radius: 8px;
  text-decoration: none;
  font-size: 12px;
  font-weight: 800;
  white-space: nowrap;
  transition: 0.3s ease;
}

.details-btn:hover {
  background: #2DBB46;
  color: #101810;
}

/* RESPONSIVE */

@media (max-width: 576px) {
  .pitch-image {
    height: 190px;
  }

  .pitch-content {
    padding: 17px;
  }

  .pitch-content h3 {
    font-size: 18px;
  }

  .pitch-footer {
    flex-wrap: wrap;
  }
}
</style>
