import { useState } from "react";
import { useQuery, useMutation, useQueryClient } from "@tanstack/react-query";
import type { Categoria, CategoriaCreate } from "../types";
import CategoriaList from "../components/categorias/CategoriaList";
import CategoriaModal from "../components/categorias/CategoriaModal";

const API = "http://localhost:8000";

async function fetchCategorias(): Promise<Categoria[]> {
  const res = await fetch(`${API}/categorias`);
  if (!res.ok) throw new Error("Error al cargar categorías");
  return res.json();
}

async function createCategoria(data: CategoriaCreate): Promise<Categoria> {
  const res = await fetch(`${API}/categorias`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data),
  });
  if (!res.ok) throw new Error("Error al crear categoría");
  return res.json();
}

async function updateCategoria(
  id: number,
  data: CategoriaCreate
): Promise<Categoria> {
  const res = await fetch(`${API}/categorias/${id}`, {
    method: "PUT",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data),
  });
  if (!res.ok) throw new Error("Error al actualizar categoría");
  return res.json();
}

async function deleteCategoria(id: number): Promise<void> {
  const res = await fetch(`${API}/categorias/${id}`, { method: "DELETE" });
  if (!res.ok) throw new Error("Error al eliminar categoría");
}

const CategoriesPage = () => {
  const queryClient = useQueryClient();
  const [isModalOpen, setIsModalOpen] = useState(false);
  const [selected, setSelected] = useState<Categoria | null>(null);

  const {
    data: categorias = [],
    isLoading,
    error,
  } = useQuery({
    queryKey: ["categorias"],
    queryFn: fetchCategorias,
  });

  const createMutation = useMutation({
    mutationFn: createCategoria,
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["categorias"] });
      handleClose();
    },
  });

  const updateMutation = useMutation({
    mutationFn: ({ id, data }: { id: number; data: CategoriaCreate }) =>
      updateCategoria(id, data),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["categorias"] });
      handleClose();
    },
  });

  const deleteMutation = useMutation({
    mutationFn: deleteCategoria,
    onSuccess: () =>
      queryClient.invalidateQueries({ queryKey: ["categorias"] }),
  });

  const handleSave = (data: CategoriaCreate) => {
    if (selected) {
      updateMutation.mutate({ id: selected.id, data });
    } else {
      createMutation.mutate(data);
    }
  };

  const handleEdit = (categoria: Categoria) => {
    setSelected(categoria);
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
        <h1 className="text-2xl font-semibold text-gray-900">Categorías</h1>
        <button
          onClick={handleNew}
          className="px-4 py-2 text-sm text-white bg-blue-600 rounded-md hover:bg-blue-700"
        >
          + Nueva Categoría
        </button>
      </div>
      <CategoriaList
        data={categorias}
        onEdit={handleEdit}
        onDelete={(id) => deleteMutation.mutate(id)}
      />
      {isModalOpen && (
        <CategoriaModal
          key={selected?.id ?? "new"}
          categoria={selected}
          onSave={handleSave}
          onClose={handleClose}
        />
      )}
    </div>
  );
};

export default CategoriesPage;
