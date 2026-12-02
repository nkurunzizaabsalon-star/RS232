// ---------------------------------------------------------------------------

#ifndef Unit4H
#define Unit4H
// ---------------------------------------------------------------------------
#include <Classes.hpp>
#include <Controls.hpp>
#include <StdCtrls.hpp>
#include <Forms.hpp>

// ---------------------------------------------------------------------------
class TForm4 : public TForm {
__published: // Composants gérés par l'EDI
	TEdit *EditNom;
	TEdit *EditMdp;
	TButton *ButtonConnexion;
	TEdit *EditCommande;
	TButton *ButtonEnvoyer;
	TMemo *MemoReponses;


	void __fastcall FormCreate(TObject *Sender);
	void __fastcall ButtonConnexionClick(TObject *Sender);
	void __fastcall ButtonEnvoyerClick(TObject *Sender);private: // Déclarations utilisateur
	HANDLE hPort;

public: // Déclarations utilisateur
	__fastcall TForm4(TComponent* Owner);
};

// ---------------------------------------------------------------------------
extern PACKAGE TForm4 *Form4;
// ---------------------------------------------------------------------------
#endif
