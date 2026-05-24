import { ComponentFixture, TestBed } from '@angular/core/testing';

import { ListaVoli } from './lista-voli';

describe('ListaVoli', () => {
  let component: ListaVoli;
  let fixture: ComponentFixture<ListaVoli>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [ListaVoli],
    }).compileComponents();

    fixture = TestBed.createComponent(ListaVoli);
    component = fixture.componentInstance;
    await fixture.whenStable();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
