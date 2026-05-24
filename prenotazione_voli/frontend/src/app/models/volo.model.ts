export interface Volo {
  id_volo: number;
  codice_volo: string;
  data_partenza: string;
  data_arrivo: string;
  posti_disponibili: number;
  prezzo: number;
  compagnia: string;
  iata_compagnia?: string;
  citta_partenza: string;
  iata_partenza: string;
  citta_arrivo: string;
  iata_arrivo: string;
  nome_aeroporto_partenza?: string;
  nome_aeroporto_arrivo?: string;
}