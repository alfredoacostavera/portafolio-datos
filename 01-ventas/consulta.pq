let
    Contenido = Binary.FromText("CSV_BASE64", BinaryEncoding.Base64),
    Origen = Csv.Document(Contenido,[Delimiter=",", Columns=5, Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Cabeceras = Table.PromoteHeaders(Origen, [PromoteAllScalars=true]),
    Tipos = Table.TransformColumnTypes(Cabeceras,{{"mes",type text},{"categoria",type text},{"unidades",Int64.Type},{"ventas_usd",Currency.Type},{"costo_usd",Currency.Type}},"en-US"),
    Anio = Table.AddColumn(Tipos,"Año",each Number.FromText(Text.Start([mes],4)),Int64.Type),
    Orden = Table.AddColumn(Anio,"Orden",each Number.FromText(Text.End([mes],2)),Int64.Type),
    Meses = {"Ene","Feb","Mar","Abr","May","Jun","Jul","Ago","Sep"},
    Periodo = Table.AddColumn(Orden,"Mes corto",each Meses{[Orden]-1},type text),
    Categorias = [#"Art & Crafts"="Arte y manualidades", Electronics="Electrónica", Games="Juegos", #"Sports & Outdoors"="Deportes y aire libre",Toys="Juguetes"],
    Traduccion = Table.TransformColumns(Periodo,{{"categoria",each Record.Field(Categorias,_),type text}}),
    Resultado = Table.RenameColumns(Table.RemoveColumns(Traduccion,{"mes"}),{{"Mes corto","Mes"},{"categoria","Categoría"},{"unidades","Unidades"},{"ventas_usd","Ingreso USD"},{"costo_usd","Costo USD"}})
in
    Resultado
