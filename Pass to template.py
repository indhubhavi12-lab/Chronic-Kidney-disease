chart = create_chart(data)
return render_template('index.html', prediction_text=result, chart=chart)