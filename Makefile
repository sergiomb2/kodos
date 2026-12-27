all:
	$(MAKE) -C kodos
	pylupdate6 kodos/*.py kodos/*.ui --ts translations/kodos_en.ts
	pylupdate6 kodos/*.py kodos/*.ui --ts translations/kodos_pl.ts
	$(MAKE) -C translations

clean:
	$(MAKE) clean -C kodos

