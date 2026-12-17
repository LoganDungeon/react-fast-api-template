import { useState, useEffect, type JSX } from "react";
import './App.scss'

type DummyData = {
    dummy_id: number;
    dummy_data: string;
}

function App(): JSX.Element {
  const [data, setData] = useState<DummyData[]>([]);
    
  useEffect(() => {
      fetch(`/backend/dummy`)
          .then((response) => response.json())
          .then((data: DummyData[]) => {
              setData(data);
          })
          .catch((error) => console.error("Error fetching papers:", error));
  }, [])

  return data == null ? (<h1>loading</h1>) : (
      <div className="App">
          <h1>Hello World</h1>
          <p>Dummy Data:</p>
          {data.map((item) => {
              return (
                  <div key={item.dummy_id}>
                      <h2>{item.dummy_id}</h2>
                      <p>{item.dummy_data}</p>
                  </div>
              );
          })}
      </div>
  );

}

export default App
