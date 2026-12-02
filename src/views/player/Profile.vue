<script setup>
import { ref, computed } from 'vue'
import { useRouter } from 'vue-router'

import Navbar from '../../components/Navbar.vue'
import Footer from '../../components/Footer.vue'
import SkillAssessment from '../../components/SkillAssessment.vue'

import {
  getCurrentUser,
  logoutUser,
  updateUserProfile
} from '../../data/auth.js'

const router = useRouter()

// Get logged-in user
const currentUser = getCurrentUser()

if (!currentUser) {
  router.replace('/login')
}

// Profile editing
const editing = ref(false)
const saved = ref(false)
const saving = ref(false)
const saveError = ref('')

const player = ref({
  name: currentUser?.name || '',
  username: '@' + (currentUser?.name || 'player')
    .toLowerCase()
    .replace(/\s+/g, '_'),
  email: currentUser?.email || '',
  phone: currentUser?.phone || '',
  location: currentUser?.location || 'Damietta, Egypt',
  position: currentUser?.position || 'Midfielder',
  bio: currentUser?.bio || 'Football lover. Always ready for a new challenge!',
  skill: currentUser?.skill ?? 50
})

// Statistics
const stats = [
  { label: 'Matches Played', value: 24, icon: 'bi-controller' },
  { label: 'Wins', value: 16, icon: 'bi-trophy' },
  { label: 'Losses', value: 8, icon: 'bi-graph-down-arrow' },
  { label: 'Win Rate', value: '67%', icon: 'bi-percent' }
]

// Match history
const history = [
  {
    id: 1,
    title: 'Friday Night Match',
    date: 'Nov 20, 2026',
    result: 'Won',
    score: '5 - 3'
  },
  {
    id: 2,
    title: 'Weekend Football',
    date: 'Nov 16, 2026',
    result: 'Lost',
    score: '2 - 4'
  },
  {
    id: 3,
    title: 'Champions Match',
    date: 'Nov 10, 2026',
    result: 'Won',
    score: '3 - 1'
  },
  {
    id: 4,
    title: 'Friendly Football',
    date: 'Nov 05, 2026',
    result: 'Won',
    score: '4 - 2'
  }
]

// Skill level
const skillLabel = computed(() => {
  if (player.value.skill >= 85) return 'Advanced'
  if (player.value.skill >= 65) return 'Intermediate'
  return 'Beginner'
})

// Update skill from AI assessment
async function updatePlayerSkill(newScore) {
  const score = Math.min(100, Math.max(0, Number(newScore)))

  player.value.skill = score

  if (!currentUser?.id) return

  try {
    await updateUserProfile(currentUser.id, {
      name: player.value.name,
      email: player.value.email,
      phone: player.value.phone,
      location: player.value.location,
      position: player.value.position,
      bio: player.value.bio,
      skill: score
    })
  } catch (error) {
    saveError.value = error.message || 'Could not save the AI skill score.'
  }
}

// Save profile
async function saveProfile() {
  saveError.value = ''

  if (!player.value.name.trim() || !player.value.email.trim()) {
    alert('Name and email are required.')
    return
  }

  if (!currentUser?.id) {
    saveError.value = 'You must be logged in to update your profile.'
    return
  }

  saving.value = true

  try {
    const safeUser = await updateUserProfile(currentUser.id, {
      name: player.value.name,
      email: player.value.email,
      phone: player.value.phone,
      location: player.value.location,
      position: player.value.position,
      bio: player.value.bio,
      skill: player.value.skill
    })

    player.value.skill = safeUser.skill
    player.value.username = '@' + safeUser.name
      .toLowerCase()
      .replace(/\s+/g, '_')

    editing.value = false
    saved.value = true

    setTimeout(() => {
      saved.value = false
    }, 3000)
  } catch (error) {
    saveError.value = error.message || 'Could not update profile.'
  } finally {
    saving.value = false
  }
}

// Logout
function handleLogout() {
  logoutUser()
  router.push('/login')
}
</script>

<template>
  <Navbar />

  <main class="profile-page">
    <div class="container">

      <!-- Profile Header -->
      <section class="profile-header">
        <div class="profile-cover"></div>

        <div class="profile-main">
          <div class="profile-avatar">M</div>

          <div class="profile-identity">
            <h1>{{ player.name }}</h1>
            <span>{{ player.username }}</span>

            <div class="profile-location">
              <i class="bi bi-geo-alt"></i>
              {{ player.location }}
            </div>
          </div>

          <div class="profile-actions">
            <button
              class="edit-btn"
              @click="editing = !editing; saved = false"
            >
              <i class="bi bi-pencil"></i>
              {{ editing ? 'Cancel Editing' : 'Edit Profile' }}
            </button>

            <button class="logout-btn" @click="handleLogout">
              <i class="bi bi-box-arrow-right"></i>
              Logout
            </button>
          </div>
        </div>
      </section>

      <!-- Success Message -->
      <div v-if="saved" class="success-message">
        <i class="bi bi-check-circle-fill"></i>
        Profile updated successfully!
      </div>

      <div class="profile-layout">

        <!-- Main Content -->
        <div class="profile-content">

          <!-- Edit Information -->
          <section v-if="editing" class="profile-card">
            <h2>Edit Personal Information</h2>

            <div class="form-grid">
              <div class="form-group">
                <label>Full Name</label>
                <input v-model="player.name" type="text">
              </div>

              <div class="form-group">
                <label>Email Address</label>
                <input v-model="player.email" type="email">
              </div>

              <div class="form-group">
                <label>Phone Number</label>
                <input v-model="player.phone" type="text">
              </div>

              <div class="form-group">
                <label>Location</label>
                <input v-model="player.location" type="text">
              </div>

              <div class="form-group">
                <label>Position</label>
                <select v-model="player.position">
                  <option>Forward</option>
                  <option>Midfielder</option>
                  <option>Defender</option>
                  <option>Goalkeeper</option>
                </select>
              </div>

              <div class="form-group">
                <label>Skill Level (0 - 100)</label>
                <input
                  v-model.number="player.skill"
                  type="number"
                  min="0"
                  max="100"
                >
              </div>

              <div class="form-group full-width">
                <label>About Me</label>
                <textarea v-model="player.bio" rows="3"></textarea>
              </div>
            </div>

            <p v-if="saveError" class="save-error">{{ saveError }}</p>

            <button
              class="save-btn"
              :disabled="saving"
              @click="saveProfile"
            >
              <i class="bi bi-check-lg"></i>
              {{ saving ? 'Saving...' : 'Save Changes' }}
            </button>
          </section>

          <!-- AI Skill Assessment -->
          <SkillAssessment
            @skill-updated="updatePlayerSkill"
          />

          <!-- About -->
          <section class="profile-card">
            <div class="card-title">
              <h2>About Me</h2>
            </div>

            <p class="bio-text">{{ player.bio }}</p>

            <div class="personal-details">
              <div>
                <i class="bi bi-envelope"></i>
                <span>{{ player.email }}</span>
              </div>

              <div>
                <i class="bi bi-telephone"></i>
                <span>{{ player.phone }}</span>
              </div>

              <div>
                <i class="bi bi-person-badge"></i>
                <span>{{ player.position }}</span>
              </div>
            </div>
          </section>

          <!-- Statistics -->
          <section class="profile-card">
            <div class="card-title">
              <h2>Performance Statistics</h2>
            </div>

            <div class="stats-grid">
              <div
                v-for="stat in stats"
                :key="stat.label"
                class="stat-card"
              >
                <i :class="`bi ${stat.icon}`"></i>
                <strong>{{ stat.value }}</strong>
                <span>{{ stat.label }}</span>
              </div>
            </div>
          </section>

          <!-- Match History -->
          <section class="profile-card">
            <div class="card-title">
              <h2>Recent Matches</h2>
              <span class="history-count">{{ history.length }} Matches</span>
            </div>

            <div class="history-list">
              <div
                v-for="item in history"
                :key="item.id"
                class="history-item"
              >
                <div class="history-icon">
                  <i class="bi bi-dribbble"></i>
                </div>

                <div class="history-info">
                  <h4>{{ item.title }}</h4>
                  <span>{{ item.date }}</span>
                </div>

                <div class="history-score">
                  <strong>{{ item.score }}</strong>
                </div>

                <span
                  class="result-badge"
                  :class="item.result.toLowerCase()"
                >
                  {{ item.result }}
                </span>
              </div>
            </div>
          </section>

        </div>

        <!-- Sidebar -->
        <aside class="profile-sidebar">

          <!-- Skill Card -->
          <section class="profile-card skill-card">
            <h2>Player Skill</h2>

            <div class="skill-circle">
              <div class="skill-circle-inner">
                <strong>{{ player.skill }}</strong>
                <span> / 100</span>
              </div>
            </div>

            <div class="skill-level">{{ skillLabel }}</div>

            <p>
              Your skill level represents your current football performance.
            </p>
          </section>

          <!-- Quick Info -->
          <section class="profile-card quick-info">
            <h2>Player Information</h2>

            <div>
              <span>Position</span>
              <strong>{{ player.position }}</strong>
            </div>

            <div>
              <span>Location</span>
              <strong>{{ player.location }}</strong>
            </div>

            <div>
              <span>Member Since</span>
              <strong>October 2026</strong>
            </div>
          </section>

        </aside>

      </div>
    </div>
  </main>

  <Footer />
</template>

<style scoped>
.profile-page {
  min-height: 100vh;
  background: #101810;
  color: #fff;
  padding: 45px 0 80px;
}

.profile-header {
  background: #1C261F;
  border: 1px solid #354438;
  border-radius: 16px;
  overflow: hidden;
  margin-bottom: 28px;
}

.profile-cover {
  height: 170px;
  background:
    linear-gradient(90deg, rgba(16,24,16,.5), rgba(57,211,83,.12)),
    url('https://images.unsplash.com/photo-1508098682722-e99c43a406b2?w=1200')
    center/cover;
}

.profile-main {
  display: flex;
  align-items: center;
  gap: 22px;
  padding: 0 30px 25px;
  margin-top: -48px;
  position: relative;
}

.profile-avatar {
  width: 105px;
  height: 105px;
  display: grid;
  place-items: center;
  border-radius: 50%;
  border: 5px solid #1C261F;
  background: #39D353;
  color: #101810;
  font-size: 40px;
  font-weight: 800;
}

.profile-identity {
  flex: 1;
  padding-top: 45px;
}

.profile-identity h1 {
  font-size: 25px;
  font-weight: 800;
  margin: 0 0 5px;
}

.profile-identity > span {
  color: #A7B3A8;
  font-size: 13px;
}

.profile-location {
  color: #A7B3A8;
  font-size: 12px;
  margin-top: 9px;
}

.profile-location i {
  color: #39D353;
  margin-right: 5px;
}

.edit-btn,
.save-btn {
  background: #39D353;
  color: #101810;
  border: none;
  border-radius: 9px;
  padding: 12px 18px;
  font-size: 13px;
  font-weight: 750;
}

.edit-btn {
  align-self: flex-end;
  margin-bottom: 5px;
}

.success-message {
  padding: 14px;
  margin-bottom: 20px;
  background: rgba(57,211,83,.1);
  color: #39D353;
  border-radius: 9px;
}

.profile-layout {
  display: grid;
  grid-template-columns: minmax(0, 1fr) 300px;
  gap: 22px;
  align-items: start;
}

.profile-content,
.profile-sidebar {
  display: flex;
  flex-direction: column;
  gap: 22px;
}

.profile-card {
  background: #1C261F;
  border: 1px solid #354438;
  border-radius: 14px;
  padding: 24px;
}

.profile-card h2 {
  font-size: 18px;
  font-weight: 750;
  margin-bottom: 20px;
}

.bio-text {
  color: #A7B3A8;
  font-size: 14px;
  line-height: 1.8;
}

.personal-details {
  display: flex;
  flex-wrap: wrap;
  gap: 18px 25px;
  padding-top: 18px;
  border-top: 1px solid #354438;
}

.personal-details div {
  display: flex;
  align-items: center;
  gap: 9px;
  color: #A7B3A8;
  font-size: 12px;
}

.personal-details i {
  color: #39D353;
}

.stats-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 12px;
}

.stat-card {
  background: #263329;
  border-radius: 11px;
  padding: 17px 10px;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 8px;
}

.stat-card i {
  color: #39D353;
  font-size: 21px;
}

.stat-card strong {
  font-size: 23px;
  font-weight: 800;
}

.stat-card span {
  color: #A7B3A8;
  font-size: 10px;
  text-align: center;
}

.card-title {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.history-count {
  color: #39D353;
  font-size: 12px;
}

.history-list {
  display: flex;
  flex-direction: column;
}

.history-item {
  display: flex;
  align-items: center;
  gap: 13px;
  padding: 15px 0;
  border-bottom: 1px solid #354438;
}

.history-item:last-child {
  border-bottom: none;
}

.history-icon {
  width: 42px;
  height: 42px;
  display: grid;
  place-items: center;
  background: #263329;
  color: #39D353;
  border-radius: 10px;
  font-size: 20px;
}

.history-info {
  flex: 1;
}

.history-info h4 {
  font-size: 13px;
  font-weight: 700;
  margin-bottom: 5px;
}

.history-info span {
  color: #758278;
  font-size: 11px;
}

.history-score strong {
  font-size: 13px;
}

.result-badge {
  font-size: 10px;
  padding: 6px 10px;
  border-radius: 6px;
}

.result-badge.won {
  background: rgba(57,211,83,.12);
  color: #39D353;
}

.result-badge.lost {
  background: rgba(255,90,90,.12);
  color: #ff7777;
}

.skill-card {
  text-align: center;
}

.skill-circle {
  width: 145px;
  height: 145px;
  margin: 15px auto;
  border-radius: 50%;
  background: conic-gradient(#39D353 0% 85%, #354438 85% 100%);
  display: grid;
  place-items: center;
}

.skill-circle-inner {
  width: 120px;
  height: 120px;
  background: #1C261F;
  border-radius: 50%;
  display: flex;
  justify-content: center;
  align-items: center;
}

.skill-circle-inner strong {
  font-size: 35px;
}

.skill-circle-inner span {
  color: #758278;
  font-size: 12px;
  margin-top: 15px;
}

.skill-level {
  color: #39D353;
  font-size: 15px;
  font-weight: 800;
}

.skill-card p {
  color: #A7B3A8;
  font-size: 12px;
  line-height: 1.7;
  margin: 12px 0 0;
}

.quick-info div {
  display: flex;
  justify-content: space-between;
  gap: 10px;
  padding: 13px 0;
  border-bottom: 1px solid #354438;
}

.quick-info div:last-child {
  border-bottom: none;
}

.quick-info div span {
  color: #A7B3A8;
  font-size: 12px;
}

.quick-info div strong {
  font-size: 12px;
  text-align: right;
}

.form-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 17px;
  margin-bottom: 20px;
}

.form-group {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.form-group label {
  color: #A7B3A8;
  font-size: 12px;
}

.form-group input,
.form-group select,
.form-group textarea {
  width: 100%;
  background: #263329;
  border: 1px solid #354438;
  border-radius: 8px;
  padding: 11px;
  color: #fff;
  outline: none;
}

.form-group input:focus,
.form-group select:focus,
.form-group textarea:focus {
  border-color: #39D353;
}

.form-group select option {
  background: #1C261F;
}

.full-width {
  grid-column: 1 / -1;
}

.save-btn {
  margin-top: 5px;
}

.save-btn:disabled {
  cursor: wait;
  opacity: 0.65;
}

.save-error {
  margin: 5px 0;
  color: #ff7777;
}

.profile-actions {
  display: flex;
  align-items: center;
  gap: 12px;
}

.logout-btn {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 12px 20px;
  background: rgba(255, 75, 75, 0.1);
  color: #ff6b6b;
  border: 1px solid rgba(255, 75, 75, 0.3);
  border-radius: 8px;
  font-weight: 600;
  transition: 0.3s;
}

.logout-btn:hover {
  background: #ff4b4b;
  color: white;
}

@media (max-width: 992px) {
  .profile-layout {
    grid-template-columns: 1fr;
  }

  .profile-sidebar {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 576px) {
  .profile-main {
    flex-wrap: wrap;
    padding: 0 18px 20px;
  }

  .profile-identity {
    padding-top: 45px;
    min-width: 180px;
  }

  .edit-btn {
    width: 100%;
  }

  .stats-grid {
    grid-template-columns: repeat(2, 1fr);
  }

  .profile-sidebar {
    display: flex;
  }

  .form-grid {
    grid-template-columns: 1fr;
  }

  .history-item {
    flex-wrap: wrap;
  }

  .profile-actions {
    width: 100%;
    flex-wrap: wrap;
  }
}
</style>