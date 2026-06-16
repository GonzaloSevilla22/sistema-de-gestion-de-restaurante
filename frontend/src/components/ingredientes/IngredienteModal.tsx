import { useForm } from "@tanstack/react-form";
import type { Ingrediente, IngredienteCreate } from "../../types";

interface Props {
  ingrediente: Ingrediente | null;
  onSave: (data: IngredienteCreate) => void;
  onClose: () => void;
}

const IngredienteModal = ({ ingrediente, onSave, onClose }: Props) => {
  const form = useForm({
    defaultValues: {
      nombre: ingrediente?.nombre ?? "",
      unidad: ingrediente?.unidad ?? "",
      stock: ingrediente?.stock ?? (null as number | null),
    },
    onSubmit: async ({ value }) => {
      onSave({
        nombre: value.nombre,
        unidad: value.unidad,
        stock: value.stock ?? undefined,
      });
    },
  });

  return (
    <div
      className="fixed inset-0 bg-black/50 flex items-center justify-center z-50"
      onClick={onClose}
    >
      <div
        className="bg-white rounded-lg p-6 w-full max-w-md shadow-xl"
        onClick={(e) => e.stopPropagation()}
      >
        <h2 className="text-lg font-semibold mb-4 text-gray-900">
          {ingrediente ? "Editar Ingrediente" : "Nuevo Ingrediente"}
        </h2>
        <form
          onSubmit={(e) => {
            e.preventDefault();
            e.stopPropagation();
            form.handleSubmit();
          }}
        >
          <div className="space-y-4">
            <form.Field
              name="nombre"
              validators={{
                onChange: ({ value }) =>
                  !value.trim() ? "El nombre es requerido" : undefined,
              }}
            >
              {(field) => (
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">
                    Nombre *
                  </label>
                  <input
                    className="w-full border border-gray-300 rounded-md px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
                    value={field.state.value}
                    onBlur={field.handleBlur}
                    onChange={(e) => field.handleChange(e.target.value)}
                  />
                  {field.state.meta.isTouched &&
                    field.state.meta.errors.length > 0 && (
                      <p className="text-red-500 text-xs mt-1">
                        {String(field.state.meta.errors[0])}
                      </p>
                    )}
                </div>
              )}
            </form.Field>
            <form.Field
              name="unidad"
              validators={{
                onChange: ({ value }) =>
                  !value.trim() ? "La unidad es requerida" : undefined,
              }}
            >
              {(field) => (
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">
                    Unidad *
                  </label>
                  <input
                    placeholder="ej: kg, litros, unidades"
                    className="w-full border border-gray-300 rounded-md px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
                    value={field.state.value}
                    onBlur={field.handleBlur}
                    onChange={(e) => field.handleChange(e.target.value)}
                  />
                  {field.state.meta.isTouched &&
                    field.state.meta.errors.length > 0 && (
                      <p className="text-red-500 text-xs mt-1">
                        {String(field.state.meta.errors[0])}
                      </p>
                    )}
                </div>
              )}
            </form.Field>
            <form.Field name="stock">
              {(field) => (
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">
                    Stock
                  </label>
                  <input
                    type="number"
                    min="0"
                    step="0.01"
                    placeholder="Opcional"
                    className="w-full border border-gray-300 rounded-md px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
                    value={field.state.value !== null ? field.state.value : ""}
                    onBlur={field.handleBlur}
                    onChange={(e) =>
                      field.handleChange(
                        e.target.value !== "" ? Number(e.target.value) : null
                      )
                    }
                  />
                </div>
              )}
            </form.Field>
          </div>
          <div className="flex justify-end gap-2 mt-6">
            <button
              type="button"
              onClick={onClose}
              className="px-4 py-2 text-sm text-gray-600 border border-gray-300 rounded-md hover:bg-gray-50"
            >
              Cancelar
            </button>
            <button
              type="submit"
              className="px-4 py-2 text-sm text-white bg-blue-600 rounded-md hover:bg-blue-700"
            >
              Guardar
            </button>
          </div>
        </form>
      </div>
    </div>
  );
};

export default IngredienteModal;
