export interface Prenotazione {
  id_prenotazione?: number;
  id_volo: number;
  nome_passeggero: string;
  cognome_passeggero: string;
  email: string;
  stato?: string;
  data_prenotazione?: string;
}