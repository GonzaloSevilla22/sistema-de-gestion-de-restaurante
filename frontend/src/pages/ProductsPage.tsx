import { useState } from "react";
import { useQuery, useMutation, useQueryClient } from "@tanstack/react-query";
import type { Categoria, Producto, ProductoCreate } from "../types";
import ProductoList from "../components/productos/ProductoList";
import ProductoModal from "../components/productos/ProductoModal";

const API = "http://localhost:8000";

async function fetchProductos(): Promise<Producto[]> {
  const res = await fetch(`${API}/productos`);
  if (!res.ok) throw new Error("Error al cargar productos");
  return res.json();
}

async function fetchCategorias(): Promise<Categoria[]> {
  const res = await fetch(`${API}/categorias`);
  if (!res.ok) throw new Error("Error al cargar categorías");
  return res.json();
}

async function createProducto(data: ProductoCreate): Promise<Producto> {
  const res = await fetch(`${API}/productos`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data),
  });
  if (!res.ok) throw new Error("Error al crear producto");
  return res.json();
}

async function updateProducto(
  id: number,
  data: ProductoCreate
): Promise<Producto> {
  const res = await fetch(`${API}/productos/${id}`, {
    method: "PUT",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data),
  });
  if (!res.ok) throw new Error("Error al actualizar producto");
  return res.json();
}

async function deleteProducto(id: number): Promise<void> {
  const res = await fetch(`${API}/productos/${id}`, { method: "DELETE" });
  if (!res.ok) throw new Error("Error al eliminar producto");
}

const ProductsPage = () => {
  const queryClient = useQueryClient();
  const [isModalOpen, setIsModalOpen] = useState(false);
  const [selected, setSelected] = useState<Producto | null>(null);

  const {
    data: productos = [],
    isLoading,
    error,
  } = useQuery({
    queryKey: ["productos"],
    queryFn: fetchProductos,
  });

  const { data: categorias = [] } = useQuery({
    queryKey: ["categorias"],
    queryFn: fetchCategorias,
  });

  const createMutation = useMutation({
    mutationFn: createProducto,
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["productos"] });
      handleClose();
    },
  });

  const updateMutation = useMutation({
    mutationFn: ({ id, data }: { id: number; data: ProductoCreate }) =>
      updateProducto(id, data),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["productos"] });
      handleClose();
    },
  });

  const deleteMutation = useMutation({
    mutationFn: deleteProducto,
    onSuccess: () =>
      queryClient.invalidateQueries({ queryKey: ["productos"] }),
  });

  const handleSave = (data: ProductoCreate) => {
    if (selected) {
      updateMutation.mutate({ id: selected.id, data });
    } else {
      createMutation.mutate(data);
    }
  };

  const handleEdit = (producto: Producto) => {
    setSelected(producto);
    setIsModalOpen(true);
  };

  const handleNew = () => {
    setSelected(null);
    setIsModalOpen(true);
  };

  const handleClose = () => {
    setIsModalOpen(false);
    setSelected(null);
  };

  if (isLoading) return <div className="p-8 text-gray-500">Cargando...</div>;
  if (error)
    return <div className="p-8 text-red-500">Error al cargar datos.</div>;

  return (
    <div className="p-8 text-left">
      <div className="flex items-center justify-between mb-6">
        <h1 className="text-2xl font-semibold text-gray-900">Productos</h1>
        <button
          onClick={handleNew}
          className="px-4 py-2 text-sm text-white bg-blue-600 rounded-md hover:bg-blue-700"
        >
          + Nuevo Producto
        </button>
      </div>
      <ProductoList
        data={productos}
        categorias={categorias}
        onEdit={handleEdit}
        onDelete={(id) => deleteMutation.mutate(id)}
      />
      {isModalOpen && (
        <ProductoModal
          key={selected?.id ?? "new"}
          producto={selected}
          onSave={handleSave}
          onClose={handleClose}
        />
      )}
    </div>
  );
};

export default ProductsPage;
