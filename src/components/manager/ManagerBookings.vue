
<script setup>
const bookings = [
  {
    id: 1001,
    player: 'Ahmed Mohamed',
    pitch: 'Champions Arena',
    date: 'Nov 28, 2026',
    time: '06:00 PM',
    status: 'Pending'
  },
  {
    id: 1002,
    player: 'Omar Ali',
    pitch: 'Green Field',
    date: 'Nov 28, 2026',
    time: '08:00 PM',
    status: 'Confirmed'
  },
  {
    id: 1003,
    player: 'Mahmoud Hassan',
    pitch: 'Football Stars',
    date: 'Nov 29, 2026',
    time: '05:00 PM',
    status: 'Pending'
  }
]
</script>

<template>
  <section class="dashboard-section">
    <div class="section-heading">
      <div>
        <h2>Recent Bookings</h2>
        <p>Latest reservations from players</p>
      </div>

      <span class="booking-count">
        {{ bookings.length }} Bookings
      </span>
    </div>

    <div class="table-wrapper">
      <table class="bookings-table">
        <thead>
          <tr>
            <th>Player</th>
            <th>Pitch</th>
            <th>Date</th>
            <th>Time</th>
            <th>Status</th>
          </tr>
        </thead>

        <tbody>
          <tr
            v-for="booking in bookings"
            :key="booking.id"
          >
            <td>{{ booking.player }}</td>
            <td>{{ booking.pitch }}</td>
            <td>{{ booking.date }}</td>
            <td>{{ booking.time }}</td>
            <td>
              <span
                class="booking-status"
                :class="booking.status.toLowerCase()"
              >
                {{ booking.status }}
              </span>
            </td>
          </tr>
        </tbody>
      </table>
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

.booking-count {
  color: #39D353;
  font-size: 13px;
}

.table-wrapper {
  overflow-x: auto;
  background: #1C261F;
  border: 1px solid #354438;
  border-radius: 12px;
}

.bookings-table {
  width: 100%;
  border-collapse: collapse;
  min-width: 650px;
}

.bookings-table th,
.bookings-table td {
  padding: 18px;
  text-align: left;
  border-bottom: 1px solid #354438;
  font-size: 13px;
}

.bookings-table th {
  color: #A7B3A8;
  font-weight: 600;
}

.bookings-table td {
  color: #fff;
}

.bookings-table tbody tr:last-child td {
  border-bottom: none;
}

.booking-status {
  padding: 6px 10px;
  border-radius: 20px;
  font-size: 11px;
  font-weight: 700;
}

.booking-status.confirmed {
  background: #39D35320;
  color: #39D353;
}

.booking-status.pending {
  background: #f39c1220;
  color: #f39c12;
}
</style>
