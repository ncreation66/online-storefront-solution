interface ProductCardProps {
  id: number;
  name: string;
  description: string;
  price: number;
}

export function ProductCard({ id, name, description, price }: ProductCardProps) {
  return (
    <div style={{ border: "1px solid #ddd", padding: "1rem", margin: "0.5rem" }}>
      <h4>{name}</h4>
      <p>{description}</p>
      <p>${(price / 100).toFixed(2)}</p>
      {/* TODO: add product image and purchase button */}
    </div>
  );
}

