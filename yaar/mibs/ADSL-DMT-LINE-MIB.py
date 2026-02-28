# SNMP MIB module (ADSL-DMT-LINE-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\ADSL-DMT-LINE-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:03:16 2026
# On host DESKTOP-8D68KPO platform Windows version 11 by user carso
# Using Python version 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)]

if 'mibBuilder' not in globals():
    import sys

    sys.stderr.write(__doc__)
    sys.exit(1)

# Import base ASN.1 objects even if this MIB does not use it

(Integer,
 OctetString,
 ObjectIdentifier) = mibBuilder.importSymbols(
    "ASN1",
    "Integer",
    "OctetString",
    "ObjectIdentifier")

(NamedValues,) = mibBuilder.importSymbols(
    "ASN1-ENUMERATION",
    "NamedValues")
(ConstraintsIntersection,
 ConstraintsUnion,
 SingleValueConstraint,
 ValueRangeConstraint,
 ValueSizeConstraint) = mibBuilder.importSymbols(
    "ASN1-REFINEMENT",
    "ConstraintsIntersection",
    "ConstraintsUnion",
    "SingleValueConstraint",
    "ValueRangeConstraint",
    "ValueSizeConstraint")

# Import SMI symbols from the MIBs this MIB depends on

(adslLCSMib,
 adslLineConfProfileName) = mibBuilder.importSymbols(
    "ADSL-LINE-MIB",
    "adslLCSMib",
    "adslLineConfProfileName")

(ifIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "ifIndex")

(ModuleCompliance,
 NotificationGroup,
 ObjectGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "ModuleCompliance",
    "NotificationGroup",
    "ObjectGroup")

(Bits,
 Counter32,
 Counter64,
 Gauge32,
 Integer32,
 IpAddress,
 ModuleIdentity,
 MibIdentifier,
 NotificationType,
 ObjectIdentity,
 MibScalar,
 MibTable,
 MibTableRow,
 MibTableColumn,
 TimeTicks,
 Unsigned32,
 iso) = mibBuilder.importSymbols(
    "SNMPv2-SMI",
    "Bits",
    "Counter32",
    "Counter64",
    "Gauge32",
    "Integer32",
    "IpAddress",
    "ModuleIdentity",
    "MibIdentifier",
    "NotificationType",
    "ObjectIdentity",
    "MibScalar",
    "MibTable",
    "MibTableRow",
    "MibTableColumn",
    "TimeTicks",
    "Unsigned32",
    "iso")

(DisplayString,
 PhysAddress,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

adslLineDmtMIB = ModuleIdentity(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 16, 2)
)
if mibBuilder.loadTexts:
    adslLineDmtMIB.setLastUpdated("9809251000Z")
if mibBuilder.loadTexts:
    adslLineDmtMIB.setOrganization("ADSL Forum")
if mibBuilder.loadTexts:
    adslLineDmtMIB.setContactInfo("Kevin Godfrey Motorola Inc. Colvilles Road, East Kilbride, Glasgow, United Kingdom. Tel: +44 1355 565597 Fax: +44 1355 261790 E-mail: ttz864@email.sps.mot.com")
if mibBuilder.loadTexts:
    adslLineDmtMIB.setDescription("Naming Conventions: Atuc -- (ATUC) modem at near (Central) end of line Atur -- (ATUR) modem at Remote end of line ES -- Errored Second. LCS -- Line Code Specific Lof -- Loss of Frame Lol -- Loss of Link Los -- Loss of Signal Lpr -- Loss of Power")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_AdslLineDmtMIBObjects_ObjectIdentity = ObjectIdentity
adslLineDmtMIBObjects = _AdslLineDmtMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 16, 2, 1)
)
_AdslLineDmtTable_Object = MibTable
adslLineDmtTable = _AdslLineDmtTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 16, 2, 1, 1)
)
if mibBuilder.loadTexts:
    adslLineDmtTable.setStatus("current")
if mibBuilder.loadTexts:
    adslLineDmtTable.setDescription("This table extends the adslLineTable and contains common attributes describing both ends of ADSL lines supported by the system.")
_AdslLineDmtEntry_Object = MibTableRow
adslLineDmtEntry = _AdslLineDmtEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 16, 2, 1, 1, 1)
)
adslLineDmtEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    adslLineDmtEntry.setStatus("current")
if mibBuilder.loadTexts:
    adslLineDmtEntry.setDescription("A set of common attributes describing both ends of an ADSL line supported by the system. There exist an entry for each ifEntry with an ifType of adsl(94).")


class _AdslLineDmtTrellis_Type(Integer32):
    """Custom type adslLineDmtTrellis based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("trellisOn", 1),
          ("trellisOff", 2))
    )


_AdslLineDmtTrellis_Type.__name__ = "Integer32"
_AdslLineDmtTrellis_Object = MibTableColumn
adslLineDmtTrellis = _AdslLineDmtTrellis_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 16, 2, 1, 1, 1, 1),
    _AdslLineDmtTrellis_Type()
)
adslLineDmtTrellis.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslLineDmtTrellis.setStatus("current")
if mibBuilder.loadTexts:
    adslLineDmtTrellis.setDescription("Reports whether the Trellis coding is used on the DMT line. Use of trellis coding is determined at line initialization with C-MSGS1 and R-MSGS1 exchanges and will not change until the line is re-initialized.")


class _AdslLineDmtEOC_Type(Integer32):
    """Custom type adslLineDmtEOC based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("transaction", 2),
          ("streaming", 3))
    )


_AdslLineDmtEOC_Type.__name__ = "Integer32"
_AdslLineDmtEOC_Object = MibTableColumn
adslLineDmtEOC = _AdslLineDmtEOC_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 16, 2, 1, 1, 1, 2),
    _AdslLineDmtEOC_Type()
)
adslLineDmtEOC.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslLineDmtEOC.setStatus("current")
if mibBuilder.loadTexts:
    adslLineDmtEOC.setDescription("Reports whether the eoc can support autonomous data streaming mode or only transaction mode. After initialization, unknown is reported until sufficient autonomous eoc messages have been transmitted to determine the true capability of both ATUs.")
_AdslAtucDmtPhysTable_Object = MibTable
adslAtucDmtPhysTable = _AdslAtucDmtPhysTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 16, 2, 1, 2)
)
if mibBuilder.loadTexts:
    adslAtucDmtPhysTable.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucDmtPhysTable.setDescription("This table extends the adslAtucPhysTable and contains specific physical layer parameters for the ATU-C class devices supported by the system.")
_AdslAtucDmtPhysEntry_Object = MibTableRow
adslAtucDmtPhysEntry = _AdslAtucDmtPhysEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 16, 2, 1, 2, 1)
)
adslAtucDmtPhysEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    adslAtucDmtPhysEntry.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucDmtPhysEntry.setDescription("A set of physical-layer parameters for an ATU-C class device supported by the system. There exists an entry for each ifEntry with an ifType of adsl(94).")


class _AdslAtucDmtIssue_Type(Integer32):
    """Custom type adslAtucDmtIssue based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("t1413Issue1", 2),
          ("t1413Issue2", 3),
          ("t1413Issue3", 4),
          ("gdmtIssue1", 5),
          ("etsiIssue1", 6))
    )


_AdslAtucDmtIssue_Type.__name__ = "Integer32"
_AdslAtucDmtIssue_Object = MibTableColumn
adslAtucDmtIssue = _AdslAtucDmtIssue_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 16, 2, 1, 2, 1, 1),
    _AdslAtucDmtIssue_Type()
)
adslAtucDmtIssue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucDmtIssue.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucDmtIssue.setDescription("Reports the issue number of the relevant standard that the DMT ADSL transceiver at the ATU-C is currently operating to. The issue number will be fixed by the hardware and is transmitted by the ATU-C in C-MSGS1 during initialization.")


class _AdslAtucDmtState_Type(Integer32):
    """Custom type adslAtucDmtState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9,
              10,
              11,
              12)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("powerUp", 2),
          ("configure", 3),
          ("idle", 4),
          ("quiet", 5),
          ("tone", 6),
          ("activating", 7),
          ("training", 8),
          ("analyzing", 9),
          ("exchange", 10),
          ("steadyState", 11),
          ("notResponding", 12))
    )


_AdslAtucDmtState_Type.__name__ = "Integer32"
_AdslAtucDmtState_Object = MibTableColumn
adslAtucDmtState = _AdslAtucDmtState_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 16, 2, 1, 2, 1, 2),
    _AdslAtucDmtState_Type()
)
adslAtucDmtState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucDmtState.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucDmtState.setDescription("Reports current state of the ATU-C DMT transceiver. The current state can change dynamically. The SNMP agent reports the state after querying the ATU-C state machine.")


class _AdslAtucDmtInterleavePath_Type(Integer32):
    """Custom type adslAtucDmtInterleavePath based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("as0", 2),
          ("as1", 3))
    )


_AdslAtucDmtInterleavePath_Type.__name__ = "Integer32"
_AdslAtucDmtInterleavePath_Object = MibTableColumn
adslAtucDmtInterleavePath = _AdslAtucDmtInterleavePath_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 16, 2, 1, 2, 1, 3),
    _AdslAtucDmtInterleavePath_Type()
)
adslAtucDmtInterleavePath.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucDmtInterleavePath.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucDmtInterleavePath.setDescription("Reports bearer channel of downstream interleaved path.")


class _AdslAtucDmtFastPath_Type(Integer32):
    """Custom type adslAtucDmtFastPath based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("as0", 2),
          ("as1", 3))
    )


_AdslAtucDmtFastPath_Type.__name__ = "Integer32"
_AdslAtucDmtFastPath_Object = MibTableColumn
adslAtucDmtFastPath = _AdslAtucDmtFastPath_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 16, 2, 1, 2, 1, 4),
    _AdslAtucDmtFastPath_Type()
)
adslAtucDmtFastPath.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucDmtFastPath.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucDmtFastPath.setDescription("Reports bearer channel of downstream fast path.")
_AdslAturDmtPhysTable_Object = MibTable
adslAturDmtPhysTable = _AdslAturDmtPhysTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 16, 2, 1, 3)
)
if mibBuilder.loadTexts:
    adslAturDmtPhysTable.setStatus("current")
if mibBuilder.loadTexts:
    adslAturDmtPhysTable.setDescription("This table extends the adslAturPhysTable and contains physical layer parameters for the ATU-R class devices supported by the system.")
_AdslAturDmtPhysEntry_Object = MibTableRow
adslAturDmtPhysEntry = _AdslAturDmtPhysEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 16, 2, 1, 3, 1)
)
adslAturDmtPhysEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    adslAturDmtPhysEntry.setStatus("current")
if mibBuilder.loadTexts:
    adslAturDmtPhysEntry.setDescription("A set of physical-layer parameters for an ATU-R class device supported by the system. There exists an entry for each ifEntry with an ifType of adsl(94).")


class _AdslAturDmtIssue_Type(Integer32):
    """Custom type adslAturDmtIssue based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("t1413Issue1", 2),
          ("t1413Issue2", 3),
          ("t1413Issue3", 4),
          ("gdmtIssue1", 5),
          ("etsiIssue1", 6))
    )


_AdslAturDmtIssue_Type.__name__ = "Integer32"
_AdslAturDmtIssue_Object = MibTableColumn
adslAturDmtIssue = _AdslAturDmtIssue_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 16, 2, 1, 3, 1, 1),
    _AdslAturDmtIssue_Type()
)
adslAturDmtIssue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturDmtIssue.setStatus("current")
if mibBuilder.loadTexts:
    adslAturDmtIssue.setDescription("Reports the issue number of the relevant standard that the DMT ADSL transceiver at the ATU-R is currently operating to. The issue number will be fixed by the hardware and is transmitted by the ATU-R in R-MSGS1 during initialization.")


class _AdslAturDmtState_Type(Integer32):
    """Custom type adslAturDmtState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("activating", 2),
          ("training", 3),
          ("analyzing", 4),
          ("exchange", 5),
          ("steadyState", 6))
    )


_AdslAturDmtState_Type.__name__ = "Integer32"
_AdslAturDmtState_Object = MibTableColumn
adslAturDmtState = _AdslAturDmtState_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 16, 2, 1, 3, 1, 2),
    _AdslAturDmtState_Type()
)
adslAturDmtState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturDmtState.setStatus("current")
if mibBuilder.loadTexts:
    adslAturDmtState.setDescription("Reports current state of the ATU-R DMT transceiver. The current state can change dynamically. ATU-R state is reported by the SNMP agent at the ATU-C which infers the state depending on the ATU-C state. When the inference cannot be made, unknown state is returned.")


class _AdslAturDmtInterleavePath_Type(Integer32):
    """Custom type adslAturDmtInterleavePath based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("ls0", 2),
          ("ls1", 3))
    )


_AdslAturDmtInterleavePath_Type.__name__ = "Integer32"
_AdslAturDmtInterleavePath_Object = MibTableColumn
adslAturDmtInterleavePath = _AdslAturDmtInterleavePath_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 16, 2, 1, 3, 1, 3),
    _AdslAturDmtInterleavePath_Type()
)
adslAturDmtInterleavePath.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturDmtInterleavePath.setStatus("current")
if mibBuilder.loadTexts:
    adslAturDmtInterleavePath.setDescription("Reports bearer channel of upstream interleaved path.")


class _AdslAturDmtFastPath_Type(Integer32):
    """Custom type adslAturDmtFastPath based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("ls0", 2),
          ("ls1", 3))
    )


_AdslAturDmtFastPath_Type.__name__ = "Integer32"
_AdslAturDmtFastPath_Object = MibTableColumn
adslAturDmtFastPath = _AdslAturDmtFastPath_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 16, 2, 1, 3, 1, 4),
    _AdslAturDmtFastPath_Type()
)
adslAturDmtFastPath.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturDmtFastPath.setStatus("current")
if mibBuilder.loadTexts:
    adslAturDmtFastPath.setDescription("Reports bearer channel of upstream fast path.")
_AdslAtucDmtChanTable_ObjectIdentity = ObjectIdentity
adslAtucDmtChanTable = _AdslAtucDmtChanTable_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 16, 2, 1, 4)
)
_AdslAturDmtChanTable_ObjectIdentity = ObjectIdentity
adslAturDmtChanTable = _AdslAturDmtChanTable_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 16, 2, 1, 5)
)
_AdslAtucDmtPerfDataTable_ObjectIdentity = ObjectIdentity
adslAtucDmtPerfDataTable = _AdslAtucDmtPerfDataTable_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 16, 2, 1, 6)
)
_AdslAturDmtPerfDataTable_ObjectIdentity = ObjectIdentity
adslAturDmtPerfDataTable = _AdslAturDmtPerfDataTable_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 16, 2, 1, 7)
)
_AdslAtucDmtIntervalTable_ObjectIdentity = ObjectIdentity
adslAtucDmtIntervalTable = _AdslAtucDmtIntervalTable_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 16, 2, 1, 8)
)
_AdslAturDmtIntervalTable_ObjectIdentity = ObjectIdentity
adslAturDmtIntervalTable = _AdslAturDmtIntervalTable_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 16, 2, 1, 9)
)
_AdslAtucDmtChanPerfDataTable_ObjectIdentity = ObjectIdentity
adslAtucDmtChanPerfDataTable = _AdslAtucDmtChanPerfDataTable_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 16, 2, 1, 10)
)
_AdslAturDmtChanPerfDataTable_ObjectIdentity = ObjectIdentity
adslAturDmtChanPerfDataTable = _AdslAturDmtChanPerfDataTable_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 16, 2, 1, 11)
)
_AdslAtucDmtChanIntervalTable_ObjectIdentity = ObjectIdentity
adslAtucDmtChanIntervalTable = _AdslAtucDmtChanIntervalTable_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 16, 2, 1, 12)
)
_AdslAturDmtChanIntervalTable_ObjectIdentity = ObjectIdentity
adslAturDmtChanIntervalTable = _AdslAturDmtChanIntervalTable_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 16, 2, 1, 13)
)
_AdslLineDmtConfProfileIndexNext_ObjectIdentity = ObjectIdentity
adslLineDmtConfProfileIndexNext = _AdslLineDmtConfProfileIndexNext_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 16, 2, 1, 14)
)
_AdslLineDmtConfProfileTable_Object = MibTable
adslLineDmtConfProfileTable = _AdslLineDmtConfProfileTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 16, 2, 1, 15)
)
if mibBuilder.loadTexts:
    adslLineDmtConfProfileTable.setStatus("current")
if mibBuilder.loadTexts:
    adslLineDmtConfProfileTable.setDescription("This table extends the adslLineConfProfileTable and contains ADSL DMT line configuration information.")
_AdslLineDmtConfProfileEntry_Object = MibTableRow
adslLineDmtConfProfileEntry = _AdslLineDmtConfProfileEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 16, 2, 1, 15, 1)
)
adslLineDmtConfProfileEntry.setIndexNames(
    (1, "ADSL-LINE-MIB", "adslLineConfProfileName"),
)
if mibBuilder.loadTexts:
    adslLineDmtConfProfileEntry.setStatus("current")
if mibBuilder.loadTexts:
    adslLineDmtConfProfileEntry.setDescription("A configuration profile containing ADSL DMT line configuration information.")


class _AdslAtucDmtConfFreqBins_Type(OctetString):
    """Custom type adslAtucDmtConfFreqBins based on OctetString"""
    defaultHexValue = "00000000"

    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
    )
    fixed_length = 4


_AdslAtucDmtConfFreqBins_Type.__name__ = "OctetString"
_AdslAtucDmtConfFreqBins_Object = MibTableColumn
adslAtucDmtConfFreqBins = _AdslAtucDmtConfFreqBins_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 16, 2, 1, 15, 1, 1),
    _AdslAtucDmtConfFreqBins_Type()
)
adslAtucDmtConfFreqBins.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    adslAtucDmtConfFreqBins.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucDmtConfFreqBins.setDescription("A string of 32 bits to enable/disable the incoming DMT frequency bins that the ATU-C receiver monitors. Each bit controls one bin with the first bit of the first octet controlling sub-carrier zero (lowest frequency bin). A bit set to 1 disables reception of the specified sub- carrier frequency bin end a 0 enables reception.")


class _AdslAturDmtConfFreqBins_Type(OctetString):
    """Custom type adslAturDmtConfFreqBins based on OctetString"""
    defaultHexValue = "0000000000000000000000000000000000000000000000000000000000000000"

    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(32, 32),
    )
    fixed_length = 32


_AdslAturDmtConfFreqBins_Type.__name__ = "OctetString"
_AdslAturDmtConfFreqBins_Object = MibTableColumn
adslAturDmtConfFreqBins = _AdslAturDmtConfFreqBins_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 16, 2, 1, 15, 1, 2),
    _AdslAturDmtConfFreqBins_Type()
)
adslAturDmtConfFreqBins.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    adslAturDmtConfFreqBins.setStatus("current")
if mibBuilder.loadTexts:
    adslAturDmtConfFreqBins.setDescription("A string of 256 bits to enable/disable the incoming DMT frequency bins that the ATU-R receiver should monitor after the next activation. The mechanism to pass adslAturDMTConfFreqBins to the ATU-R is vendor specific. Each bit controls one bin with the first bit of the first octet controlling sub-carrier zero (lowest frequency bin). A bit set to 1 disables reception of the specified sub-carrier frequency bin end a 0 enables reception.")


class _AdslLineDmtConfMode_Type(Integer32):
    """Custom type adslLineDmtConfMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("echoCancel", 1),
          ("freqDivMux", 2))
    )


_AdslLineDmtConfMode_Type.__name__ = "Integer32"
_AdslLineDmtConfMode_Object = MibTableColumn
adslLineDmtConfMode = _AdslLineDmtConfMode_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 16, 2, 1, 15, 1, 3),
    _AdslLineDmtConfMode_Type()
)
adslLineDmtConfMode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    adslLineDmtConfMode.setStatus("current")
if mibBuilder.loadTexts:
    adslLineDmtConfMode.setDescription("Defines the operational mode of the DMT ADSL transceiver. Configured in the C-MSG1 and C-MSG-RA exchanges.")


class _AdslLineDmtConfTrellis_Type(Integer32):
    """Custom type adslLineDmtConfTrellis based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enable", 1),
          ("disable", 2))
    )


_AdslLineDmtConfTrellis_Type.__name__ = "Integer32"
_AdslLineDmtConfTrellis_Object = MibTableColumn
adslLineDmtConfTrellis = _AdslLineDmtConfTrellis_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 16, 2, 1, 15, 1, 4),
    _AdslLineDmtConfTrellis_Type()
)
adslLineDmtConfTrellis.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    adslLineDmtConfTrellis.setStatus("current")
if mibBuilder.loadTexts:
    adslLineDmtConfTrellis.setDescription("Enables the Trellis coder of the DMT transceiver. Configured in the C-MSG1 and C-MSG-RA exchanges.")


class _AdslLineDmtConfEOC_Type(Integer32):
    """Custom type adslLineDmtConfEOC based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("byte", 1),
          ("streaming", 2))
    )


_AdslLineDmtConfEOC_Type.__name__ = "Integer32"
_AdslLineDmtConfEOC_Object = MibTableColumn
adslLineDmtConfEOC = _AdslLineDmtConfEOC_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 16, 2, 1, 15, 1, 5),
    _AdslLineDmtConfEOC_Type()
)
adslLineDmtConfEOC.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    adslLineDmtConfEOC.setStatus("current")
if mibBuilder.loadTexts:
    adslLineDmtConfEOC.setDescription("Defines the embedded operations channel mode for the DMT ADSL line.")


class _AdslAtucDmtConfInterleavePath_Type(Integer32):
    """Custom type adslAtucDmtConfInterleavePath based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("as0", 2),
          ("as1", 3))
    )


_AdslAtucDmtConfInterleavePath_Type.__name__ = "Integer32"
_AdslAtucDmtConfInterleavePath_Object = MibTableColumn
adslAtucDmtConfInterleavePath = _AdslAtucDmtConfInterleavePath_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 16, 2, 1, 15, 1, 6),
    _AdslAtucDmtConfInterleavePath_Type()
)
adslAtucDmtConfInterleavePath.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    adslAtucDmtConfInterleavePath.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucDmtConfInterleavePath.setDescription("Target channel for downstream interleave data path.")


class _AdslAtucDmtConfFastPath_Type(Integer32):
    """Custom type adslAtucDmtConfFastPath based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("as0", 2),
          ("as1", 3))
    )


_AdslAtucDmtConfFastPath_Type.__name__ = "Integer32"
_AdslAtucDmtConfFastPath_Object = MibTableColumn
adslAtucDmtConfFastPath = _AdslAtucDmtConfFastPath_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 16, 2, 1, 15, 1, 7),
    _AdslAtucDmtConfFastPath_Type()
)
adslAtucDmtConfFastPath.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    adslAtucDmtConfFastPath.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucDmtConfFastPath.setDescription("Target channel for downstream fast data path.")


class _AdslAturDmtConfInterleavePath_Type(Integer32):
    """Custom type adslAturDmtConfInterleavePath based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("ls0", 2),
          ("ls1", 3))
    )


_AdslAturDmtConfInterleavePath_Type.__name__ = "Integer32"
_AdslAturDmtConfInterleavePath_Object = MibTableColumn
adslAturDmtConfInterleavePath = _AdslAturDmtConfInterleavePath_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 16, 2, 1, 15, 1, 8),
    _AdslAturDmtConfInterleavePath_Type()
)
adslAturDmtConfInterleavePath.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    adslAturDmtConfInterleavePath.setStatus("current")
if mibBuilder.loadTexts:
    adslAturDmtConfInterleavePath.setDescription("Target channel for upstream interleave data path.")


class _AdslAturDmtConfFastPath_Type(Integer32):
    """Custom type adslAturDmtConfFastPath based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("ls0", 2),
          ("ls1", 3))
    )


_AdslAturDmtConfFastPath_Type.__name__ = "Integer32"
_AdslAturDmtConfFastPath_Object = MibTableColumn
adslAturDmtConfFastPath = _AdslAturDmtConfFastPath_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 16, 2, 1, 15, 1, 9),
    _AdslAturDmtConfFastPath_Type()
)
adslAturDmtConfFastPath.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    adslAturDmtConfFastPath.setStatus("current")
if mibBuilder.loadTexts:
    adslAturDmtConfFastPath.setDescription("Target channel for upstream fast data path.")
_AdslLineDmtAlarmConfProfileIndexNext_ObjectIdentity = ObjectIdentity
adslLineDmtAlarmConfProfileIndexNext = _AdslLineDmtAlarmConfProfileIndexNext_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 16, 2, 1, 16)
)
_AdslLineDmtAlarmConfProfileTable_ObjectIdentity = ObjectIdentity
adslLineDmtAlarmConfProfileTable = _AdslLineDmtAlarmConfProfileTable_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 16, 2, 1, 17)
)
_AdslDmtLineMIBNotificationsPrefix_ObjectIdentity = ObjectIdentity
adslDmtLineMIBNotificationsPrefix = _AdslDmtLineMIBNotificationsPrefix_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 16, 2, 2)
)
_AdslDmtLineMIBNotifications_ObjectIdentity = ObjectIdentity
adslDmtLineMIBNotifications = _AdslDmtLineMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 16, 2, 2, 0)
)
_AdslLineDmtMIBConformance_ObjectIdentity = ObjectIdentity
adslLineDmtMIBConformance = _AdslLineDmtMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 16, 2, 3)
)
_AdslLineDmtMIBCompliances_ObjectIdentity = ObjectIdentity
adslLineDmtMIBCompliances = _AdslLineDmtMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 16, 2, 3, 1)
)
_AdslLineDmtMIBGroups_ObjectIdentity = ObjectIdentity
adslLineDmtMIBGroups = _AdslLineDmtMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 16, 2, 3, 2)
)

# Managed Objects groups

adslLineDmtGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 16, 2, 3, 2, 1)
)
adslLineDmtGroup.setObjects(
      *(("ADSL-DMT-LINE-MIB", "adslLineDmtTrellis"),
        ("ADSL-DMT-LINE-MIB", "adslLineDmtEOC"))
)
if mibBuilder.loadTexts:
    adslLineDmtGroup.setStatus("current")
if mibBuilder.loadTexts:
    adslLineDmtGroup.setDescription("A collection of managed objects defining the attributes of an ADSL line supportings modems using the DMT line code.")

adslAtucDmtPhysGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 16, 2, 3, 2, 2)
)
adslAtucDmtPhysGroup.setObjects(
      *(("ADSL-DMT-LINE-MIB", "adslAtucDmtIssue"),
        ("ADSL-DMT-LINE-MIB", "adslAtucDmtState"),
        ("ADSL-DMT-LINE-MIB", "adslAtucDmtInterleavePath"),
        ("ADSL-DMT-LINE-MIB", "adslAtucDmtFastPath"))
)
if mibBuilder.loadTexts:
    adslAtucDmtPhysGroup.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucDmtPhysGroup.setDescription("A collection of managed objects defining the physical-layer parameters of an ATU-C using the DMT line code.")

adslAturDmtPhysGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 16, 2, 3, 2, 3)
)
adslAturDmtPhysGroup.setObjects(
      *(("ADSL-DMT-LINE-MIB", "adslAturDmtIssue"),
        ("ADSL-DMT-LINE-MIB", "adslAturDmtState"),
        ("ADSL-DMT-LINE-MIB", "adslAturDmtInterleavePath"),
        ("ADSL-DMT-LINE-MIB", "adslAturDmtFastPath"))
)
if mibBuilder.loadTexts:
    adslAturDmtPhysGroup.setStatus("current")
if mibBuilder.loadTexts:
    adslAturDmtPhysGroup.setDescription("A collection of managed objects defining the physical-layer parameters of an ATU-R using the DMT line code.")

adslLineDmtConfProfileGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 16, 2, 3, 2, 4)
)
adslLineDmtConfProfileGroup.setObjects(
      *(("ADSL-DMT-LINE-MIB", "adslAtucDmtConfFreqBins"),
        ("ADSL-DMT-LINE-MIB", "adslAturDmtConfFreqBins"),
        ("ADSL-DMT-LINE-MIB", "adslLineDmtConfMode"),
        ("ADSL-DMT-LINE-MIB", "adslLineDmtConfTrellis"),
        ("ADSL-DMT-LINE-MIB", "adslLineDmtConfEOC"),
        ("ADSL-DMT-LINE-MIB", "adslAtucDmtConfInterleavePath"),
        ("ADSL-DMT-LINE-MIB", "adslAtucDmtConfFastPath"),
        ("ADSL-DMT-LINE-MIB", "adslAturDmtConfInterleavePath"),
        ("ADSL-DMT-LINE-MIB", "adslAturDmtConfFastPath"))
)
if mibBuilder.loadTexts:
    adslLineDmtConfProfileGroup.setStatus("current")
if mibBuilder.loadTexts:
    adslLineDmtConfProfileGroup.setDescription("A collection of managed objects defining the line configuration information associated with one or more ADSL ATU class devices implementing the DMT line code.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

adslDMTLineMibCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 16, 2, 3, 1, 1)
)
adslDMTLineMibCompliance.setObjects(
      *(("ADSL-DMT-LINE-MIB", "adslLineDmtGroup"),
        ("ADSL-DMT-LINE-MIB", "adslAtucDmtPhysGroup"),
        ("ADSL-DMT-LINE-MIB", "adslAturDmtPhysGroup"),
        ("ADSL-DMT-LINE-MIB", "adslLineDmtConfProfileGroup"))
)
if mibBuilder.loadTexts:
    adslDMTLineMibCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    adslDMTLineMibCompliance.setDescription("The compliance statement for SNMP entities which have ADSL DMT interfaces.")

adslLineDmtMIBAturCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 16, 2, 3, 1, 2)
)
adslLineDmtMIBAturCompliance.setObjects(
      *(("ADSL-DMT-LINE-MIB", "adslLineDmtGroup"),
        ("ADSL-DMT-LINE-MIB", "adslAturDmtPhysGroup"),
        ("ADSL-DMT-LINE-MIB", "adslLineDmtConfProfileGroup"))
)
if mibBuilder.loadTexts:
    adslLineDmtMIBAturCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    adslLineDmtMIBAturCompliance.setDescription("The compliance statement for SNMP entities which manage ADSL DMT ATU-R interfaces.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "ADSL-DMT-LINE-MIB",
    **{"adslLineDmtMIB": adslLineDmtMIB,
       "adslLineDmtMIBObjects": adslLineDmtMIBObjects,
       "adslLineDmtTable": adslLineDmtTable,
       "adslLineDmtEntry": adslLineDmtEntry,
       "adslLineDmtTrellis": adslLineDmtTrellis,
       "adslLineDmtEOC": adslLineDmtEOC,
       "adslAtucDmtPhysTable": adslAtucDmtPhysTable,
       "adslAtucDmtPhysEntry": adslAtucDmtPhysEntry,
       "adslAtucDmtIssue": adslAtucDmtIssue,
       "adslAtucDmtState": adslAtucDmtState,
       "adslAtucDmtInterleavePath": adslAtucDmtInterleavePath,
       "adslAtucDmtFastPath": adslAtucDmtFastPath,
       "adslAturDmtPhysTable": adslAturDmtPhysTable,
       "adslAturDmtPhysEntry": adslAturDmtPhysEntry,
       "adslAturDmtIssue": adslAturDmtIssue,
       "adslAturDmtState": adslAturDmtState,
       "adslAturDmtInterleavePath": adslAturDmtInterleavePath,
       "adslAturDmtFastPath": adslAturDmtFastPath,
       "adslAtucDmtChanTable": adslAtucDmtChanTable,
       "adslAturDmtChanTable": adslAturDmtChanTable,
       "adslAtucDmtPerfDataTable": adslAtucDmtPerfDataTable,
       "adslAturDmtPerfDataTable": adslAturDmtPerfDataTable,
       "adslAtucDmtIntervalTable": adslAtucDmtIntervalTable,
       "adslAturDmtIntervalTable": adslAturDmtIntervalTable,
       "adslAtucDmtChanPerfDataTable": adslAtucDmtChanPerfDataTable,
       "adslAturDmtChanPerfDataTable": adslAturDmtChanPerfDataTable,
       "adslAtucDmtChanIntervalTable": adslAtucDmtChanIntervalTable,
       "adslAturDmtChanIntervalTable": adslAturDmtChanIntervalTable,
       "adslLineDmtConfProfileIndexNext": adslLineDmtConfProfileIndexNext,
       "adslLineDmtConfProfileTable": adslLineDmtConfProfileTable,
       "adslLineDmtConfProfileEntry": adslLineDmtConfProfileEntry,
       "adslAtucDmtConfFreqBins": adslAtucDmtConfFreqBins,
       "adslAturDmtConfFreqBins": adslAturDmtConfFreqBins,
       "adslLineDmtConfMode": adslLineDmtConfMode,
       "adslLineDmtConfTrellis": adslLineDmtConfTrellis,
       "adslLineDmtConfEOC": adslLineDmtConfEOC,
       "adslAtucDmtConfInterleavePath": adslAtucDmtConfInterleavePath,
       "adslAtucDmtConfFastPath": adslAtucDmtConfFastPath,
       "adslAturDmtConfInterleavePath": adslAturDmtConfInterleavePath,
       "adslAturDmtConfFastPath": adslAturDmtConfFastPath,
       "adslLineDmtAlarmConfProfileIndexNext": adslLineDmtAlarmConfProfileIndexNext,
       "adslLineDmtAlarmConfProfileTable": adslLineDmtAlarmConfProfileTable,
       "adslDmtLineMIBNotificationsPrefix": adslDmtLineMIBNotificationsPrefix,
       "adslDmtLineMIBNotifications": adslDmtLineMIBNotifications,
       "adslLineDmtMIBConformance": adslLineDmtMIBConformance,
       "adslLineDmtMIBCompliances": adslLineDmtMIBCompliances,
       "adslDMTLineMibCompliance": adslDMTLineMibCompliance,
       "adslLineDmtMIBAturCompliance": adslLineDmtMIBAturCompliance,
       "adslLineDmtMIBGroups": adslLineDmtMIBGroups,
       "adslLineDmtGroup": adslLineDmtGroup,
       "adslAtucDmtPhysGroup": adslAtucDmtPhysGroup,
       "adslAturDmtPhysGroup": adslAturDmtPhysGroup,
       "adslLineDmtConfProfileGroup": adslLineDmtConfProfileGroup}
)
