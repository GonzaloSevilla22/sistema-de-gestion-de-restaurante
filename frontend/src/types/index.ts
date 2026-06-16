export interface Categoria {
  id: number;
  nombre: string;
  descripcion: string | null;
}

export interface CategoriaCreate {
  nombre: string;
  descripcion?: string;
}

export interface CategoriaUpdate {
  nombre?: string;
  descripcion?: string;
}

export interface Producto {
  id: number;
  nombre: string;
  descripcion: string | null;
  precio: number;
  categoria_id: number;
}

export interface ProductoCreate {
  nombre: string;
  descripcion?: string;
  precio: number;
  categoria_id: number;
}

export interface ProductoUpdate {
  nombre?: string;
  descripcion?: string;
  precio?: number;
  categoria_id?: number;
}

export interface Ingrediente {
  id: number;
  nombre: string;
  unidad: string;
  stock: number | null;
}

export interface IngredienteCreate {
  nombre: string;
  unidad: string;
  stock?: number;
}

export interface IngredienteUpdate {
  nombre?: string;
  unidad?: string;
  stock?: number;
}

export interface Pedido {
  id: number;
  fecha: string;
  estado: string;
  total: number;
}

export interface PedidoCreate {
  estado: string;
  total: number;
}

export interface PedidoUpdate {
  estado?: string;
  total?: number;
}

export interface DetallePedido {
  id: number;
  pedido_id: number;
  producto_id: number;
  cantidad: number;
  precio_unitario: number;
  subtotal: number;
}

export interface DetallePedidoCreate {
  pedido_id: number;
  producto_id: number;
  cantidad: number;
  precio_unitario: number;
}
