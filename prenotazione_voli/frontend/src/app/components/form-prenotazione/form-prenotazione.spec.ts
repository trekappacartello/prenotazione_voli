import { ComponentFixture, TestBed } from '@angular/core/testing';

import { FormPrenotazione } from './form-prenotazione';

describe('FormPrenotazione', () => {
  let component: FormPrenotazione;
  let fixture: ComponentFixture<FormPrenotazione>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [FormPrenotazione],
    }).compileComponents();

    fixture = TestBed.createComponent(FormPrenotazione);
    component = fixture.componentInstance;
    await fixture.whenStable();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
