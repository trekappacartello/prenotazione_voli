import { Component, OnInit, ChangeDetectorRef } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { ActivatedRoute, Router, RouterLink } from '@angular/router';
import { ApiService } from '../../services/api.service';
import { Volo } from '../../models/volo.model';

@Component({
  selector: 'app-form-prenotazione',
  standalone: true,
  imports: [CommonModule, FormsModule, RouterLink],
  templateUrl: './form-prenotazione.html'
})
export class FormPrenotazioneComponent implements OnInit {
  volo: Volo | null = null;
  nome = '';
  cognome = '';
  email = '';
  invio = false;
  successo = false;
  errore = '';

  constructor(
    private api: ApiService,
    private route: ActivatedRoute,
    private router: Router,
    private cdr: ChangeDetectorRef
  ) {}

  ngOnInit(): void {
    const id = Number(this.route.snapshot.paramMap.get('id'));
    this.api.getVolo(id).subscribe({
      next: (v) => {
        this.volo = v;
        this.cdr.detectChanges();
      },
      error: () => {
        this.errore = 'Volo non trovato.';
        this.cdr.detectChanges();
      }
    });
  }

  prenota(): void {
    if (!this.nome || !this.cognome || !this.email) {
      this.errore = 'Tutti i campi sono obbligatori.';
      this.cdr.detectChanges();
      return;
    }
    if (!this.email.includes('@')) {
      this.errore = 'Email non valida.';
      this.cdr.detectChanges();
      return;
    }
    this.errore = '';
    this.invio = true;
    this.cdr.detectChanges();

    this.api.creaPrenotazione({
      id_volo: this.volo!.id_volo,
      nome_passeggero: this.nome,
      cognome_passeggero: this.cognome,
      email: this.email
    }).subscribe({
      next: () => {
        this.successo = true;
        this.invio = false;
        this.cdr.detectChanges();
        setTimeout(() => this.router.navigate(['/voli']), 2000);
      },
      error: (err) => {
        this.errore = err.error?.errore || 'Errore nella prenotazione.';
        this.invio = false;
        this.cdr.detectChanges();
      }
    });
  }
}