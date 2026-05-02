explanation = explain_result(result, data)
return render_template('index.html', prediction_text=result, explanation=explanation)