SELECT 'MySQL' AS source, COUNT(*) FROM raw.fournisseur_mysql
UNION ALL
SELECT 'PostgreSQL', COUNT(*) FROM raw.personne_postgres
UNION ALL
SELECT 'CSV', COUNT(*) FROM raw.fournisseur_excel;
SELECT * FROM public.typefournisseur;