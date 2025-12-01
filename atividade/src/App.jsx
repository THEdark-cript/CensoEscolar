import Header from './Componentes/Header.jsx';
import Main from './Componentes/Main.jsx';
import Footer from './Componentes/Footer.jsx';
import 'bootstrap/dist/css/bootstrap.min.css';
import React from "react";

function App() {
  return (
    <div className="app-container">
      <Header />
      <main className="main-container">
      <Main />
      </main>
      <Footer />
    </div>
    
  );
}

export default App;
