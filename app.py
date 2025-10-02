from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Simulating two in-memory databases
products = []
clients = []

# --- ROTA PRINCIPAL (DASHBOARD) ---
@app.route('/')
def index():
    """Renderiza a página inicial com links para Produtos e Clientes."""
    return render_template('index.html')

# --- ROTAS PARA PRODUTOS ---

@app.route('/products')
def indexProduct():
    """Exibe a lista de todos os produtos."""
    return render_template('indexProduct.html', products=products)

@app.route('/createProduct', methods=['GET', 'POST'])
def createProduct():
    """Cria um novo produto."""
    if request.method == 'POST':
        name = request.form['name']
        description = request.form['description']
        price = request.form['price']
        
        # Adiciona o novo produto à lista
        product = {'id': len(products) + 1, 'name': name, 'description': description, 'price': price}
        products.append(product)
        
        return redirect(url_for('indexProduct'))
    return render_template('createProduct.html')

@app.route('/updateProduct/<int:id>', methods=['GET', 'POST'])
def updateProduct(id):
    """Atualiza um produto existente."""
    product = next((p for p in products if p['id'] == id), None)
    if request.method == 'POST':
        product['name'] = request.form['name']
        product['description'] = request.form['description']
        product['price'] = request.form['price']
        return redirect(url_for('indexProduct'))
    return render_template('updateProduct.html', product=product)

@app.route('/deleteProduct/<int:id>')
def deleteProduct(id):
    """Deleta um produto."""
    global products
    products = [p for p in products if p['id'] != id]
    return redirect(url_for('indexProduct'))


# --- ROTAS PARA CLIENTES ---

@app.route('/clients')
def indexClient():
    """Exibe a lista de todos os clientes."""
    return render_template('indexClient.html', clients=clients)

@app.route('/createClient', methods=['GET', 'POST'])
def createClient():
    """Cria um novo cliente."""
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        phone = request.form['phone']

        # Adiciona o novo cliente à lista
        client = {'id': len(clients) + 1, 'name': name, 'email': email, 'phone': phone}
        clients.append(client)

        return redirect(url_for('indexClient'))
    return render_template('createClient.html')

@app.route('/updateClient/<int:id>', methods=['GET', 'POST'])
def updateClient(id):
    """Atualiza um cliente existente."""
    client = next((c for c in clients if c['id'] == id), None)
    if request.method == 'POST':
        client['name'] = request.form['name']
        client['email'] = request.form['email']
        client['phone'] = request.form['phone']
        return redirect(url_for('indexClient'))
    return render_template('updateClient.html', client=client)

@app.route('/deleteClient/<int:id>')
def deleteClient(id):
    """Deleta um cliente."""
    global clients
    clients = [c for c in clients if c['id'] != id]
    return redirect(url_for('indexClient'))

if __name__ == '__main__':
    app.run(debug=True)
