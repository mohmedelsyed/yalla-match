
<script setup>
import { ref, computed } from 'vue'
import { useRouter } from 'vue-router'
import Navbar from '../../components/Navbar.vue'
import Footer from '../../components/Footer.vue'
import { getCurrentUser } from '../../data/auth'

const router = useRouter()
const API_URL = '/api'

const matchData = ref({
  title: '',
  location: '',
  pitchName: '',
  date: '',
  time: '',
  level: 'Beginner',
  format: '5 vs 5',
  maxPlayers: 10,
  price: 50,
  description: ''
})

const errors = ref({})
const successMessage = ref('')
const isSubmitting = ref(false)

const today = computed(() => {
  const date = new Date()
  const year = date.getFullYear()
  const month = String(date.getMonth() + 1).padStart(2, '0')
  const day = String(date.getDate()).padStart(2, '0')

  return `${year}-${month}-${day}`
})

function validateForm() {
  errors.value = {}

  if (!matchData.value.title.trim()) {
    errors.value.title = 'Match title is required.'
  }

  if (!matchData.value.location) {
    errors.value.location = 'Please select a location.'
  }

  if (!matchData.value.pitchName.trim()) {
    errors.value.pitchName = 'Pitch name is required.'
  }

  if (!matchData.value.date) {
    errors.value.date = 'Please select a date.'
  } else if (matchData.value.date < today.value) {
    errors.value.date = 'Date cannot be in the past.'
  }

  if (!matchData.value.time) {
    errors.value.time = 'Please select a time.'
  } else if (
    matchData.value.date === today.value &&
    matchData.value.time <= getCurrentTime()
  ) {
    errors.value.time = 'Please select a time that has not passed.'
  }

  if (!matchData.value.description.trim()) {
    errors.value.description = 'Please add a description.'
  }

  return Object.keys(errors.value).length === 0
}

function getCurrentTime() {
  const now = new Date()
  const hours = String(now.getHours()).padStart(2, '0')
  const minutes = String(now.getMinutes()).padStart(2, '0')

  return `${hours}:${minutes}`
}

async function createMatch() {
  successMessage.value = ''

  if (isSubmitting.value) return
  if (!validateForm()) return

  const currentUser = getCurrentUser()

  if (!currentUser?.id) {
    errors.value.general = 'Please login before creating a match.'
    return
  }

  isSubmitting.value = true

  try {
    const response = await fetch(`${API_URL}/matches`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        title: matchData.value.title.trim(),
        location: `${matchData.value.location}, Egypt`,
        pitch_name: matchData.value.pitchName.trim(),
        date: matchData.value.date,
        time: matchData.value.time,
        level: matchData.value.level,
        format: matchData.value.format,
        max_players: Number(matchData.value.maxPlayers),
        price: Number(matchData.value.price),
        description: matchData.value.description.trim(),
        organizer_id: currentUser.id
      })
    })

    const responseBody = await response.text()
    let data = null

    if (responseBody) {
      try {
        data = JSON.parse(responseBody)
      } catch {
        throw new Error(
          `The server returned an invalid response (HTTP ${response.status}).`
        )
      }
    }

    if (!response.ok || !data?.success) {
      throw new Error(
        data?.message ||
          (responseBody
            ? `Failed to create match (HTTP ${response.status}).`
            : `The server returned an empty response (HTTP ${response.status}). Make sure the Flask backend is running.`)
      )
    }

    successMessage.value = 'Your match has been created successfully!'

    setTimeout(() => {
      router.push('/matches')
    }, 1200)

  } catch (error) {
    console.error('Create match error:', error)
    errors.value.general =
      error.message || 'Cannot connect to the server. Please try again.'
  } finally {
    isSubmitting.value = false
  }
}
</script>

<template>
  <Navbar />

  <main class="create-match-page">
    <div class="container">

      <div class="page-heading">
        <span class="section-label">ORGANIZE YOUR GAME</span>
        <h1>Create a Match</h1>
        <p>Bring players together and organize your next football game.</p>
      </div>

      <div class="form-container">

        <form @submit.prevent="createMatch">

          <div class="form-section">
            <h3><i class="bi bi-info-circle"></i> Match Information</h3>

            <div class="form-group">
              <label>Match Title</label>
              <input
                v-model="matchData.title"
                type="text"
                placeholder="Example: Friday Night Football"
              />
              <small v-if="errors.title" class="error-message">
                {{ errors.title }}
              </small>
            </div>

            <div class="form-row">
              <div class="form-group">
                <label>Location</label>
                <select v-model="matchData.location">
                  <option value="">Select Location</option>
                  <option value="New Cairo">New Cairo</option>
                  <option value="Nasr City">Nasr City</option>
                  <option value="Damietta">Damietta</option>
                  <option value="Alexandria">Alexandria</option>
                  <option value="Giza">Giza</option>
                </select>
                <small v-if="errors.location" class="error-message">
                  {{ errors.location }}
                </small>
              </div>

              <div class="form-group">
                <label>Pitch Name</label>
                <input
                  v-model="matchData.pitchName"
                  type="text"
                  placeholder="Enter pitch name"
                />
                <small v-if="errors.pitchName" class="error-message">
                  {{ errors.pitchName }}
                </small>
              </div>
            </div>
          </div>

          <div class="form-section">
            <h3><i class="bi bi-calendar-event"></i> Date & Time</h3>

            <div class="form-row">
              <div class="form-group">
                <label>Match Date</label>
                <input
                  v-model="matchData.date"
                  type="date"
                  lang="en-GB"
                  :min="today"
                />
                <small v-if="errors.date" class="error-message">
                  {{ errors.date }}
                </small>
              </div>

              <div class="form-group">
                <label>Match Time</label>
                <input v-model="matchData.time" type="time" />
                <small v-if="errors.time" class="error-message">
                  {{ errors.time }}
                </small>
              </div>
            </div>
          </div>

          <div class="form-section">
            <h3><i class="bi bi-people"></i> Game Settings</h3>

            <div class="form-row">
              <div class="form-group">
                <label>Skill Level</label>
                <select v-model="matchData.level">
                  <option value="Beginner">Beginner</option>
                  <option value="Intermediate">Intermediate</option>
                  <option value="Advanced">Advanced</option>
                </select>
              </div>

              <div class="form-group">
                <label>Match Format</label>
                <select v-model="matchData.format">
                  <option value="5 vs 5">5 vs 5</option>
                  <option value="6 vs 6">6 vs 6</option>
                  <option value="7 vs 7">7 vs 7</option>
                  <option value="11 vs 11">11 vs 11</option>
                </select>
              </div>
            </div>

            <div class="form-row">
              <div class="form-group">
                <label>Maximum Players</label>
                <select v-model="matchData.maxPlayers">
                  <option :value="10">10 Players</option>
                  <option :value="12">12 Players</option>
                  <option :value="14">14 Players</option>
                  <option :value="22">22 Players</option>
                </select>
              </div>

              <div class="form-group">
                <label>Price Per Player (EGP)</label>
                <input
                  v-model.number="matchData.price"
                  type="number"
                  min="0"
                  placeholder="50"
                />
              </div>
            </div>
          </div>

          <div class="form-section">
            <h3><i class="bi bi-card-text"></i> Match Description</h3>

            <div class="form-group">
              <label>Description</label>
              <textarea
                v-model="matchData.description"
                rows="5"
                placeholder="Tell players more about your match..."
              ></textarea>
              <small v-if="errors.description" class="error-message">
                {{ errors.description }}
              </small>
            </div>
          </div>

          <div v-if="errors.general" class="error-message">
            {{ errors.general }}
          </div>

          <div v-if="successMessage" class="success-message">
            <i class="bi bi-check-circle-fill"></i>
            {{ successMessage }}
          </div>

          <div class="form-actions">
            <RouterLink to="/matches" class="cancel-btn">
              Cancel
            </RouterLink>

            <button
              type="submit"
              class="submit-btn"
              :disabled="isSubmitting"
            >
              {{ isSubmitting ? 'Creating...' : 'Create Match' }}
              <i class="bi bi-arrow-right"></i>
            </button>
          </div>

        </form>
      </div>
    </div>
  </main>

  <Footer />
</template>

<style scoped>
.create-match-page {
  min-height: 100vh;
  background: var(--bg-primary);
  color: var(--text-primary);
  padding: 65px 0 90px;
}

.page-heading {
  text-align: center;
  margin-bottom: 40px;
}

.section-label {
  color: var(--primary-color);
  font-size: 13px;
  font-weight: 700;
  letter-spacing: 2px;
}

.page-heading h1 {
  font-size: 42px;
  font-weight: 800;
  margin: 12px 0;
}

.page-heading p {
  color: var(--text-secondary);
}

.form-container {
  max-width: 850px;
  margin: auto;
  padding: 35px;
  background: var(--bg-secondary);
  border: 1px solid var(--border-color);
  border-radius: 15px;
}

.form-section {
  margin-bottom: 35px;
}

.form-section h3 {
  font-size: 19px;
  font-weight: 700;
  padding-bottom: 15px;
  margin-bottom: 22px;
  border-bottom: 1px solid var(--border-color);
}

.form-section h3 i {
  color: var(--primary-color);
  margin-right: 8px;
}

.form-group {
  display: flex;
  flex-direction: column;
  margin-bottom: 20px;
  flex: 1;
}

.form-group label {
  font-size: 14px;
  font-weight: 600;
  margin-bottom: 9px;
}

.form-group input,
.form-group select,
.form-group textarea {
  width: 100%;
  padding: 13px 15px;
  background: var(--bg-primary);
  color: white;
  border: 1px solid var(--border-color);
  border-radius: 8px;
  outline: none;
}

.form-group input:focus,
.form-group select:focus,
.form-group textarea:focus {
  border-color: var(--primary-color);
}

.form-group select option {
  background: var(--bg-secondary);
}

.form-group input::placeholder,
.form-group textarea::placeholder {
  color: var(--text-muted);
}

.form-group textarea {
  resize: vertical;
}

.form-row {
  display: flex;
  gap: 20px;
}

.error-message {
  color: #ff6868;
  margin-top: 7px;
}

.success-message {
  padding: 15px;
  margin-bottom: 20px;
  color: var(--primary-color);
  background: rgba(57, 211, 83, 0.1);
  border: 1px solid var(--primary-color);
  border-radius: 8px;
}

.success-message i {
  margin-right: 8px;
}

.form-actions {
  display: flex;
  justify-content: flex-end;
  gap: 15px;
  padding-top: 15px;
}

.cancel-btn,
.submit-btn {
  padding: 13px 24px;
  border-radius: 8px;
  font-weight: 700;
  text-decoration: none;
  transition: 0.3s;
}

.cancel-btn {
  color: white;
  border: 1px solid var(--border-color);
}

.cancel-btn:hover {
  background: var(--bg-tertiary);
  color: white;
}

.submit-btn {
  color: #101810;
  background: var(--primary-color);
  border: none;
  cursor: pointer;
}

.submit-btn:hover {
  background: var(--primary-hover);
  transform: translateY(-2px);
}

.submit-btn:disabled {
  opacity: 0.6;
  cursor: not-allowed;
  transform: none;
}

@media (max-width: 576px) {
  .form-container {
    padding: 20px;
  }

  .form-row {
    flex-direction: column;
    gap: 0;
  }

  .page-heading h1 {
    font-size: 32px;
  }

  .form-actions {
    flex-direction: column-reverse;
  }

  .form-actions a,
  .form-actions button {
    text-align: center;
    width: 100%;
  }
}
</style>
