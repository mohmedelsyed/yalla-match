<script setup>

import { RouterLink } from 'vue-router'

<RouterLink
  to="/manager/add-pitch"
  class="primary-btn"
>
  <i class="bi bi-plus-lg"></i>
  Add New Pitch
</RouterLink>

const router = useRouter()
const pitches = [
  {
    id: 1,
    name: 'Champions Arena',
    location: 'New Damietta',
    price: 500,
    status: 'Active',
    bookings: 12
  },
  {
    id: 2,
    name: 'Green Field',
    location: 'Damietta City',
    price: 400,
    status: 'Active',
    bookings: 9
  },
  {
    id: 3,
    name: 'Football Stars',
    location: 'Ras El Bar',
    price: 600,
    status: 'Inactive',
    bookings: 7
  }
]
</script>

<template>
  <section class="dashboard-section">
    <div class="section-heading">
      <div>
        <h2>My Pitches</h2>
        <p>Manage your football pitches</p>
      </div>

      <button class="primary-btn" @click="router.push('/manager/add-pitch')">
        <i class="bi bi-plus-lg"></i>
        Add New Pitch
      </button>
    </div>

    <div class="pitches-grid">
      <div v-for="pitch in pitches" :key="pitch.id" class="pitch-card">
        <div class="pitch-top">
          <div class="pitch-icon">
            <i class="bi bi-dribbble"></i>
          </div>

          <span class="status" :class="pitch.status.toLowerCase()">
            {{ pitch.status }}
          </span>
        </div>

        <h3>{{ pitch.name }}</h3>

        <p class="pitch-location">
          <i class="bi bi-geo-alt"></i>
          {{ pitch.location }}
        </p>

        <div class="pitch-info">
          <div>
            <strong>{{ pitch.price }} EGP</strong>
            <span>Per Hour</span>
          </div>

          <div>
            <strong>{{ pitch.bookings }}</strong>
            <span>Bookings</span>
          </div>
        </div>

        <button class="manage-btn">
          Manage Pitch
          <i class="bi bi-arrow-right"></i>
        </button>
      </div>
    </div>
  </section>
</template>

<style scoped>
.dashboard-section {
  margin-bottom: 55px;
}

.section-heading {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 15px;
  margin-bottom: 22px;
}

.section-heading h2 {
  font-size: 22px;
  font-weight: 800;
  margin-bottom: 7px;
}

.section-heading p {
  color: #A7B3A8;
  font-size: 14px;
}

.primary-btn {
  display: flex;
  align-items: center;
  gap: 9px;
  background: #39D353;
  color: #101810;
  border: none;
  padding: 12px 18px;
  border-radius: 8px;
  font-weight: 750;
  cursor: pointer;
}

.pitches-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 18px;
}

.pitch-card {
  background: #1C261F;
  border: 1px solid #354438;
  border-radius: 13px;
  padding: 22px;
}

.pitch-top {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 20px;
}

.pitch-icon {
  width: 45px;
  height: 45px;
  display: grid;
  place-items: center;
  border-radius: 10px;
  background: #263329;
  color: #39D353;
  font-size: 22px;
}

.status {
  padding: 6px 10px;
  border-radius: 20px;
  font-size: 11px;
  font-weight: 700;
}

.status.active {
  background: #39D35320;
  color: #39D353;
}

.status.inactive {
  background: #ff777720;
  color: #ff7777;
}

.pitch-card h3 {
  font-size: 17px;
  margin-bottom: 10px;
}

.pitch-location {
  color: #A7B3A8;
  font-size: 12px;
  margin-bottom: 22px;
}

.pitch-location i {
  color: #39D353;
  margin-right: 5px;
}

.pitch-info {
  display: flex;
  justify-content: space-between;
  border-top: 1px solid #354438;
  padding-top: 18px;
  margin-bottom: 18px;
}

.pitch-info div {
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.pitch-info strong {
  font-size: 15px;
}

.pitch-info span {
  color: #A7B3A8;
  font-size: 11px;
}

.manage-btn {
  width: 100%;
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 12px;
  background: transparent;
  border: 1px solid #39D353;
  border-radius: 8px;
  color: #39D353;
  font-weight: 700;
  cursor: pointer;
}


.primary-btn {
  display: flex;
  align-items: center;
  gap: 9px;
  background: #39D353;
  color: #101810;
  border: none;
  padding: 12px 18px;
  border-radius: 8px;
  font-weight: 750;
  cursor: pointer;
  text-decoration: none;
}

@media (max-width: 992px) {
  .pitches-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 576px) {
  .pitches-grid {
    grid-template-columns: 1fr;
  }

  .section-heading {
    align-items: flex-start;
    flex-direction: column;
  }
}
</style>
