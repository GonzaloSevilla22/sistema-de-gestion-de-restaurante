import { Link, useLocation } from "react-router-dom";

const navItems = [
  { to: "/categories", label: "Categorías" },
  { to: "/products", label: "Productos" },
  { to: "/ingredients", label: "Ingredientes" },
];

const Navbar = () => {
  const location = useLocation();

  return (
    <nav className="bg-white border-b border-gray-200 px-6 py-3 flex gap-6 items-center">
      <span className="font-semibold text-gray-800 mr-4">TP5 · Catálogo</span>
      {navItems.map(({ to, label }) => (
        <Link
          key={to}
          to={to}
          className={`text-sm font-medium transition-colors ${
            location.pathname === to
              ? "text-blue-600 border-b-2 border-blue-600 pb-0.5"
              : "text-gray-500 hover:text-gray-900"
          }`}
        >
          {label}
        </Link>
      ))}
    </nav>
  );
};

export default Navbar;
