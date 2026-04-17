<template>
  <div class="container">
    <h1>車輛派遣系統</h1>

    <section class="dashboard">
      <h2>統計儀表板</h2>
      <div class="stats-cards">
        <div class="card">
          <h3>總車輛數</h3>
          <p class="value">{{ stats.total_vehicles }}</p>
        </div>
        <div class="card">
          <h3>可用車輛</h3>
          <p class="value">{{ stats.available_vehicles }}</p>
        </div>
        <div class="card">
          <h3>已租用</h3>
          <p class="value">{{ stats.rented_vehicles }}</p>
        </div>
        <div class="card">
          <h3>總派遣次數</h3>
          <p class="value">{{ stats.total_dispatches }}</p>
        </div>
      </div>
    </section>

    <section class="add-vehicle">
      <h2>新增車輛</h2>
      <form @submit.prevent="addVehicle">
        <input v-model="newVehicle.brand" placeholder="品牌" required />
        <input v-model="newVehicle.model" placeholder="型號" required />
        <input v-model="newVehicle.license" placeholder="車牌" required />
        <button type="submit">新增</button>
      </form>
    </section>

    <section class="vehicle-list">
      <h2>車輛清單</h2>
      <table>
        <thead>
          <tr>
            <th>品牌</th>
            <th>型號</th>
            <th>車牌</th>
            <th>狀態</th>
            <th>操作</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="vehicle in vehicles" :key="vehicle.id">
            <td>{{ vehicle.brand }}</td>
            <td>{{ vehicle.model }}</td>
            <td>{{ vehicle.license_plate }}</td>
            <td>{{ vehicle.status }}</td>
            <td>
              <button v-if="vehicle.status === 'available'" @click="startDispatch(vehicle.id)">開始派遣</button>
              <button v-else-if="vehicle.status === 'rented'" @click="endDispatchForVehicle(vehicle.id)">結束派遣</button>
            </td>
          </tr>
        </tbody>
      </table>
    </section>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'

const vehicles = ref([])
const stats = ref({ total_vehicles: 0, available_vehicles: 0, rented_vehicles: 0, total_dispatches: 0 })
const newVehicle = ref({ brand: '', model: '', license: '' })

const fetchStats = async () => {
  try {
    const res = await fetch('/api/stats')
    if (!res.ok) throw new Error('獲取統計失敗')
    stats.value = await res.json()
  } catch (err) {
    console.error(err)
  }
}

const fetchVehicles = async () => {
  try {
    const res = await fetch('/api/vehicles')
    if (!res.ok) throw new Error('獲取車輛失敗')
    vehicles.value = await res.json()
    await fetchStats() // 更新車輛時同步更新統計
  } catch (err) {
    console.error(err)
    alert('無法載入車輛清單：' + err.message)
  }
}

const addVehicle = async () => {
  try {
    const res = await fetch('/api/vehicles', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(newVehicle.value)
    })
    if (!res.ok) throw new Error('新增車輛失敗')
    
    newVehicle.value = { brand: '', model: '', license: '' }
    await fetchVehicles()
    alert('車輛新增成功！')
  } catch (err) {
    console.error(err)
    alert('車輛新增發生錯誤：' + err.message)
  }
}

const startDispatch = async (vehicleId) => {
  try {
    const res = await fetch('/api/dispatch/start', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ vehicle_id: vehicleId })
    })
    if (!res.ok) throw new Error('伺服器回應錯誤')
    
    const result = await res.json()
    if (result.success) {
      await fetchVehicles()
    } else {
      alert(result.error)
    }
  } catch (err) {
    alert('啟動派遣失敗：' + err.message)
  }
}

const endDispatchForVehicle = async (vehicleId) => {
  try {
    const dRes = await fetch('/api/dispatches')
    if (!dRes.ok) throw new Error('無法獲取派遣記錄')
    
    const dispatches = await dRes.json()
    const activeDispatch = dispatches.find(d => d.vehicle_id === vehicleId && d.status === 'active')
    
    if (activeDispatch) {
      const res = await fetch('/api/dispatch/end', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ dispatch_id: activeDispatch.id })
      })
      if (!res.ok) throw new Error('結束派遣失敗')
      await fetchVehicles()
    } else {
      alert('找不到該車輛的活動派遣記錄')
    }
  } catch (err) {
    alert('操作失敗：' + err.message)
  }
}

onMounted(fetchVehicles)
</script>

<style scoped>
.container { max-width: 800px; margin: 0 auto; padding: 20px; font-family: sans-serif; }
.stats-cards { display: flex; gap: 15px; margin-bottom: 30px; }
.card { flex: 1; background: #f9f9f9; padding: 15px; border-radius: 8px; box-shadow: 0 2px 4px rgba(0,0,0,0.1); text-align: center; }
.card h3 { margin: 0; font-size: 14px; color: #666; }
.card .value { margin: 10px 0 0; font-size: 24px; font-weight: bold; color: #333; }
table { width: 100%; border-collapse: collapse; margin-top: 20px; }
th, td { border: 1px solid #ddd; padding: 8px; text-align: left; }
th { background-color: #f4f4f4; }
form { display: flex; gap: 10px; margin-bottom: 20px; }
input { padding: 5px; }
button { padding: 5px 10px; cursor: pointer; }
</style>
