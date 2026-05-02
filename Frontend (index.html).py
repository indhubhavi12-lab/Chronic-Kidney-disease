<div class="container mt-5">
  <h2 class="text-center">CKD Prediction</h2>

  <form action="/predict" method="post" class="card p-4 shadow">
    <input class="form-control mb-2" name="glucose" placeholder="Blood Glucose" required>
    <input class="form-control mb-2" name="urea" placeholder="Blood Urea" required>
    <input class="form-control mb-2" name="creatinine" placeholder="Serum Creatinine" required>
    <input class="form-control mb-2" name="pcv" placeholder="Packed Cell Volume" required>
    <input class="form-control mb-2" name="wbc" placeholder="White Blood Count" required>

    <button class="btn btn-primary">Predict</button>
  </form>

  <h4 class="text-center mt-3">{{ prediction_text }}</h4>
</div>