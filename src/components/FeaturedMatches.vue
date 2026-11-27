
<script setup>
import MatchCard from './MatchCard.vue'

const matches = [
  {
    id: 1,
    title: 'Friday Night Match',
    location: 'New Cairo, Egypt',
    date: 'Friday, November 28',
    time: '08:00 PM',
    players: 8,
    maxPlayers: 10,
    level: 'Intermediate'
  },
  {
    id: 2,
    title: 'Weekend Football',
    location: 'Nasr City, Egypt',
    date: 'Saturday, November 29',
    time: '06:00 PM',
    players: 6,
    maxPlayers: 10,
    level: 'Beginner'
  },
  {
    id: 3,
    title: 'Champions Match',
    location: 'Damietta, Egypt',
    date: 'Sunday, November 30',
    time: '09:00 PM',
    players: 9,
    maxPlayers: 10,
    level: 'Advanced'
  }
]
</script>

<template>
  <section class="featured-matches">
    <div class="container">

      <div class="section-header">
        <div>
          <span class="section-tag">FIND YOUR TEAM</span>
          <h2>Upcoming <span>Matches.</span></h2>
          <p>Join a game, meet new players, and enjoy the match.</p>
        </div>

        <RouterLink to="/matches" class="view-all">
          View All Matches
          <i class="bi bi-arrow-right"></i>
        </RouterLink>
      </div>

      <div class="row g-4">
        <div
          class="col-lg-4 col-md-6"
          v-for="match in matches"
          :key="match.id"
        >
          <MatchCard :match="match" />
        </div>
      </div>

    </div>
  </section>
</template>

<style scoped>
.featured-matches {
  background: #1C261F;
  padding: 80px 0;
}

.section-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-end;
  gap: 20px;
  margin-bottom: 40px;
}

.section-tag {
  color: #39D353;
  font-size: 11px;
  font-weight: 700;
  letter-spacing: 2px;
}

.section-header h2 {
  color: #fff;
  font-size: 42px;
  font-weight: 900;
  margin: 12px 0;
}

.section-header h2 span {
  color: #39D353;
}

.section-header p {
  color: #A7B3A8;
  font-size: 15px;
  margin: 0;
}

.view-all {
  display: inline-flex;
  align-items: center;
  gap: 10px;
  color: #39D353;
  text-decoration: none;
  font-size: 14px;
  font-weight: 700;
  white-space: nowrap;
  transition: 0.3s ease;
}

.view-all:hover {
  color: #fff;
  transform: translateX(5px);
}

@media (max-width: 768px) {
  .featured-matches {
    padding: 60px 0;
  }

  .section-header {
    align-items: flex-start;
    flex-direction: column;
  }

  .section-header h2 {
    font-size: 34px;
  }
}

@media (max-width: 480px) {
  .section-header h2 {
    font-size: 29px;
  }
}
</style>
