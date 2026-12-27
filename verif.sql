SELECT 'MySQL' AS source, COUNT(*) FROM raw.fournisseur_mysql
UNION ALL
SELECT 'PostgreSQL', COUNT(*) FROM raw.personne_postgres
UNION ALL
SELECT 'CSV', COUNT(*) FROM raw.fournisseur_excel;
SELECT * FROM public.typefournisseur;

SELECT source, COUNT(*) AS nombre
FROM public.fournisseur
GROUP BY source
ORDER BY source;

SELECT
    source,
    type_frns,
    COUNT(*) AS nombre
FROM public.fournisseur
GROUP BY source, type_frns
ORDER BY source, type_frns;

SELECT
    source,
    nom,
    prenom,
    societe,
    nom_normalise
FROM public.fournisseur
ORDER BY source, id;