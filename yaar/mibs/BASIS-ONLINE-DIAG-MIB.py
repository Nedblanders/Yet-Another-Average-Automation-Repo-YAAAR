# SNMP MIB module (BASIS-ONLINE-DIAG-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\BASIS-ONLINE-DIAG-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:04:42 2026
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

(axisDiagnostics,) = mibBuilder.importSymbols(
    "BASIS-MIB",
    "axisDiagnostics")

(ciscoWan,) = mibBuilder.importSymbols(
    "CISCOWAN-SMI",
    "ciscoWan")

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

basisOnlineDiagMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 80)
)
if mibBuilder.loadTexts:
    basisOnlineDiagMIB.setRevisions(
        ("2003-06-11 00:00",)
    )
if mibBuilder.loadTexts:
    basisOnlineDiagMIB.setLastUpdated("200306110000Z")
if mibBuilder.loadTexts:
    basisOnlineDiagMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    basisOnlineDiagMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    basisOnlineDiagMIB.setDescription("This MIB contains information on the online diagnostics in MGX82xx(MGX8250, MGX8220, MGX8230 etc) products.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_OnlineDiagnostics_ObjectIdentity = ObjectIdentity
onlineDiagnostics = _OnlineDiagnostics_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 110, 6, 3)
)


class _DiagType_Type(Integer32):
    """Custom type diagType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("post", 1),
          ("onlinediag", 2))
    )


_DiagType_Type.__name__ = "Integer32"
_DiagType_Object = MibScalar
diagType = _DiagType_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 6, 3, 1),
    _DiagType_Type()
)
diagType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    diagType.setStatus("current")
if mibBuilder.loadTexts:
    diagType.setDescription("This is used to identify the type of diagnostics. post (1) : Power On Self Test. onlineDiag(2) : Online Diagnostics. When a trap is sent to report diagnostics results this is used as a varbind to indicate the type of diagnostics.")


class _DiagResult_Type(Integer32):
    """Custom type diagResult based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("passed", 1),
          ("failed", 2))
    )


_DiagResult_Type.__name__ = "Integer32"
_DiagResult_Object = MibScalar
diagResult = _DiagResult_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 6, 3, 2),
    _DiagResult_Type()
)
diagResult.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    diagResult.setStatus("current")
if mibBuilder.loadTexts:
    diagResult.setDescription("This is used to indicate the result of the diagnostics.")


class _DiagTestId_Type(Integer32):
    """Custom type diagTestId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_DiagTestId_Type.__name__ = "Integer32"
_DiagTestId_Object = MibScalar
diagTestId = _DiagTestId_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 6, 3, 3),
    _DiagTestId_Type()
)
diagTestId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    diagTestId.setStatus("current")
if mibBuilder.loadTexts:
    diagTestId.setDescription("This is used to indicate the test number of the diagnostics test that failed. The value depends upon the implementation in the each of the MGX82xx product.")
_BoDiagMIBConformance_ObjectIdentity = ObjectIdentity
boDiagMIBConformance = _BoDiagMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 80, 2)
)
_BoDiagMIBCompliances_ObjectIdentity = ObjectIdentity
boDiagMIBCompliances = _BoDiagMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 80, 2, 1)
)
_BoDiagMIBGroups_ObjectIdentity = ObjectIdentity
boDiagMIBGroups = _BoDiagMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 80, 2, 2)
)

# Managed Objects groups

boDiagGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 80, 2, 2, 1)
)
boDiagGroup.setObjects(
      *(("BASIS-ONLINE-DIAG-MIB", "diagType"),
        ("BASIS-ONLINE-DIAG-MIB", "diagResult"),
        ("BASIS-ONLINE-DIAG-MIB", "diagTestId"))
)
if mibBuilder.loadTexts:
    boDiagGroup.setStatus("current")
if mibBuilder.loadTexts:
    boDiagGroup.setDescription("A collection of objects providing the online diagnostics information.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

boDiagCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 80, 2, 1, 1)
)
boDiagCompliance.setObjects(
    ("BASIS-ONLINE-DIAG-MIB", "boDiagGroup")
)
if mibBuilder.loadTexts:
    boDiagCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    boDiagCompliance.setDescription("The compliance statement for entities which implement the basis online diagnostics MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "BASIS-ONLINE-DIAG-MIB",
    **{"onlineDiagnostics": onlineDiagnostics,
       "diagType": diagType,
       "diagResult": diagResult,
       "diagTestId": diagTestId,
       "basisOnlineDiagMIB": basisOnlineDiagMIB,
       "boDiagMIBConformance": boDiagMIBConformance,
       "boDiagMIBCompliances": boDiagMIBCompliances,
       "boDiagCompliance": boDiagCompliance,
       "boDiagMIBGroups": boDiagMIBGroups,
       "boDiagGroup": boDiagGroup}
)
