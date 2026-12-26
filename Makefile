all: kodos/kodos_rc.py
	$(MAKE) -C kodos
	pylupdate6 kodos/*.py kodos/*.ui --ts translations/kodos_en.ts
	pylupdate6 kodos/*.py kodos/*.ui --ts translations/kodos_pl.ts
	$(MAKE) -C translations

clean:
	$(RM) -fv kodos/kodos_rc.py
	$(MAKE) clean -C kodos

kodos/kodos_rc.py: kodos.qrc
	/usr/lib64/qt6/libexec/rcc -g python -o $@ $<
