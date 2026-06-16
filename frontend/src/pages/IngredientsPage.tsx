import { useState } from "react";
import { useQuery, useMutation, useQueryClient } from "@tanstack/react-query";
import type { Ingrediente, IngredienteCreate } from "../types";
import IngredienteList from "../components/ingredientes/IngredienteList";
import IngredienteModal from "../components/ingredientes/IngredienteModal";

const API = "http://localhost:8000";

async function fetchIngredientes(): Promise<Ingrediente[]> {
  const res = await fetch(`${API}/ingredientes`);
  if (!res.ok) throw new Error("Error al cargar ingredientes");
  return res.json();
}

async function createIngrediente(data: IngredienteCreate): Promise<Ingrediente> {
  const res = await fetch(`${API}/ingredientes`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data),
  });
  if (!res.ok) throw new Error("Error al crear ingrediente");
  return res.json();
}

async function updateIngrediente(
  id: number,
  data: IngredienteCreate
): Promise<Ingrediente> {
  const res = await fetch(`${API}/ingredientes/${id}`, {
    method: "PUT",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data),
  });
  if (!res.ok) throw new Error("Error al actualizar ingrediente");
  return res.json();
}

async function deleteIngrediente(id: number): Promise<void> {
  const res = await fetch(`${API}/ingredientes/${id}`, { method: "DELETE" });
  if (!res.ok) throw new Error("Error al eliminar ingrediente");
}

const IngredientsPage = () => {
  const queryClient = useQueryClient();
  const [isModalOpen, setIsModalOpen] = useState(false);
  const [selected, setSelected] = useState<Ingrediente | null>(null);

  const {
    data: ingredientes = [],
    isLoading,
    error,
  } = useQuery({
    queryKey: ["ingredientes"],
    queryFn: fetchIngredientes,
  });

  const createMutation = useMutation({
    mutationFn: createIngrediente,
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["ingredientes"] });
      handleClose();
    },
  });

  const updateMutation = useMutation({
    mutationFn: ({ id, data }: { id: number; data: IngredienteCreate }) =>
      updateIngrediente(id, data),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["ingredientes"] });
      handleClose();
    },
  });

  const deleteMutation = useMutation({
    mutationFn: deleteIngrediente,
    onSuccess: () =>
      queryClient.invalidateQueries({ queryKey: ["ingredientes"] }),
  });

  const handleSave = (data: IngredienteCreate) => {
    if (selected) {
      updateMutation.mutate({ id: selected.id, data });
    } else {
      createMutation.mutate(data);
    }
  };

  const handleEdit = (ingrediente: Ingrediente) => {
    setSelected(ingrediente);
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
        <h1 className="text-2xl font-semibold text-gray-900">Ingredientes</h1>
        <button
          onClick={handleNew}
          className="px-4 py-2 text-sm text-white bg-blue-600 rounded-md hover:bg-blue-700"
        >
          + Nuevo Ingrediente
        </button>
      </div>
      <IngredienteList
        data={ingredientes}
        onEdit={handleEdit}
        onDelete={(id) => deleteMutation.mutate(id)}
      />
      {isModalOpen && (
        <IngredienteModal
          key={selected?.id ?? "new"}
          ingrediente={selected}
          onSave={handleSave}
          onClose={handleClose}
        />
      )}
    </div>
  );
};

export default IngredientsPage;
