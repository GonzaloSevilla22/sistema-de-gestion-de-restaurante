import {
  createColumnHelper,
  flexRender,
  getCoreRowModel,
  useReactTable,
} from "@tanstack/react-table";
import type { Categoria, Producto } from "../../types";

interface Props {
  data: Producto[];
  categorias: Categoria[];
  onEdit: (producto: Producto) => void;
  onDelete: (id: number) => void;
}

const columnHelper = createColumnHelper<Producto>();

const ProductoList = ({ data, categorias, onEdit, onDelete }: Props) => {
  const columns = [
    columnHelper.accessor("nombre", {
      header: "Nombre",
      cell: (info) => info.getValue(),
    }),
    columnHelper.accessor("precio", {
      header: "Precio",
      cell: (info) => `$${info.getValue().toFixed(2)}`,
    }),
    columnHelper.accessor("categoria_id", {
      header: "Categoría",
      cell: (info) =>
        categorias.find((c) => c.id === info.getValue())?.nombre ?? "—",
    }),
    columnHelper.accessor("descripcion", {
      header: "Descripción",
      cell: (info) => info.getValue() ?? "—",
    }),
    columnHelper.display({
      id: "acciones",
      header: "Acciones",
      cell: ({ row }) => (
        <div className="flex gap-2">
          <button
            onClick={() => onEdit(row.original)}
            className="text-sm text-blue-600 hover:text-blue-800 font-medium"
          >
            Editar
          </button>
          <button
            onClick={() => onDelete(row.original.id)}
            className="text-sm text-red-600 hover:text-red-800 font-medium"
          >
            Eliminar
          </button>
        </div>
      ),
    }),
  ];

  const table = useReactTable({
    data,
    columns,
    getCoreRowModel: getCoreRowModel(),
  });

  return (
    <div className="overflow-x-auto border border-gray-200 rounded-lg">
      <table className="min-w-full divide-y divide-gray-200">
        <thead className="bg-gray-50">
          {table.getHeaderGroups().map((headerGroup) => (
            <tr key={headerGroup.id}>
              {headerGroup.headers.map((header) => (
                <th
                  key={header.id}
                  className="px-4 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider"
                >
                  {flexRender(header.column.columnDef.header, header.getContext())}
                </th>
              ))}
            </tr>
          ))}
        </thead>
        <tbody className="bg-white divide-y divide-gray-200">
          {table.getRowModel().rows.map((row) => (
            <tr key={row.id} className="hover:bg-gray-50">
              {row.getVisibleCells().map((cell) => (
                <td key={cell.id} className="px-4 py-3 text-sm text-gray-900">
                  {flexRender(cell.column.columnDef.cell, cell.getContext())}
                </td>
              ))}
            </tr>
          ))}
        </tbody>
      </table>
      {data.length === 0 && (
        <p className="text-center text-gray-400 py-8 text-sm">
          No hay productos registrados.
        </p>
      )}
    </div>
  );
};

export default ProductoList;
