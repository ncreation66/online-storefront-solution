import { Link } from "react-router-dom";

export function NavBar() {
    return (
        <nav style={{ padding: "0.5rem 1rem", borderBottom: "1px solid #ddd" }}>
            <Link to="/" style={{ marginRight: "1rem" }}>
                Home
            </Link>
            <Link to="/builder" style={{ marginRight: "1rem" }}>
                Builder
            </Link>
            <Link to="/admin">
                Admin
            </Link>
        </nav>
    );
}

