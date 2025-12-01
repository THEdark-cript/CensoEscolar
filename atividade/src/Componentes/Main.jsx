import React from 'react';
import Card from 'react-bootstrap/Card';
import Button from 'react-bootstrap/Button';
import Carousel from 'react-bootstrap/Carousel';
import img1 from '../assets/img1.avif';
import img2 from '../assets/img2.avif';
import img3 from '../assets/img3.avif';
import top3Data from "../datasets/ies_paraiba_top3.json";
import './Main.css';

function Main() {
  return (
    <div className="page-container">
      <Carousel data-bs-theme="white" className="carousel">
        <Carousel.Item>
          <img className="d-block w-100" src={img1} alt="Primeiro slide" />
          <Carousel.Caption>
            <h5>Primeiro slide</h5>
            <p>Descrição da primeira imagem.</p>
          </Carousel.Caption>
        </Carousel.Item>

        <Carousel.Item>
          <img className="d-block w-100" src={img2} alt="Segundo slide" />
          <Carousel.Caption>
            <h5>Segundo slide</h5>
            <p>Descrição da segunda imagem.</p>
          </Carousel.Caption>
        </Carousel.Item>

        <Carousel.Item>
          <img className="d-block w-100" src={img3} alt="Terceiro slide" />
          <Carousel.Caption>
            <h5>Terceiro slide</h5>
            <p>Descrição da terceira imagem.</p>
          </Carousel.Caption>
        </Carousel.Item>
      </Carousel>

       {/* Cards */}
      <div className="cards-container">
        {top3Data.map((ie, index) => (
          <Card style={{ width: '18rem' }} key={index}>
            <Card.Img variant="top" src={ie.img_url} />
            <Card.Body>
              <Card.Title>{ie.NO_ENTIDADE}</Card.Title>
              <Card.Text>
                Município: {ie.NO_MUNICIPIO} <br />
                Total de Matrículas: {ie.TOTAL_MATRICULAS}
              </Card.Text>
              <div className="d-flex justify-content-center">
                <Button variant="primary">Saiba Mais</Button>
              </div>
            </Card.Body>
          </Card>
        ))}
      </div>
    </div>
  );
}

export default Main;
