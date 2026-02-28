# SNMP MIB module (PCUBE-SMI) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\PCUBE-SMI.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:36:48 2026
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

(ModuleCompliance,
 NotificationGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "ModuleCompliance",
    "NotificationGroup")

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
 enterprises,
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
    "enterprises",
    "iso")

(DisplayString,
 PhysAddress,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

pcube = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 5655)
)
if mibBuilder.loadTexts:
    pcube.setRevisions(
        ("2002-01-14 20:00",)
    )
if mibBuilder.loadTexts:
    pcube.setLastUpdated("200201142000Z")
if mibBuilder.loadTexts:
    pcube.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    pcube.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-sce@cisco.com")
if mibBuilder.loadTexts:
    pcube.setDescription("The Structure of Management Information for the Pcube enterprise.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_PcubeProducts_ObjectIdentity = ObjectIdentity
pcubeProducts = _PcubeProducts_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 5655, 1)
)
if mibBuilder.loadTexts:
    pcubeProducts.setStatus("current")
if mibBuilder.loadTexts:
    pcubeProducts.setDescription("pcubeProducts is the root OBJECT IDENTIFIER from which sysObjectID values are assigned. Actual values are defined in PCUBE-PRODUCTS-MIB.")
_PcubeModules_ObjectIdentity = ObjectIdentity
pcubeModules = _PcubeModules_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 5655, 2)
)
if mibBuilder.loadTexts:
    pcubeModules.setStatus("current")
if mibBuilder.loadTexts:
    pcubeModules.setDescription("pcubeModules provides a root object identifier from which MODULE-IDENTITY values may be assigned.")
_PcubeMgmt_ObjectIdentity = ObjectIdentity
pcubeMgmt = _PcubeMgmt_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 5655, 3)
)
if mibBuilder.loadTexts:
    pcubeMgmt.setStatus("current")
if mibBuilder.loadTexts:
    pcubeMgmt.setDescription("pcubeMgmt is the main subtree for new MIB development.")
_PcubeWorkgroup_ObjectIdentity = ObjectIdentity
pcubeWorkgroup = _PcubeWorkgroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 5655, 4)
)
if mibBuilder.loadTexts:
    pcubeWorkgroup.setStatus("current")
if mibBuilder.loadTexts:
    pcubeWorkgroup.setDescription("pcubeWorkgroup is the main subtree for objects and events of P-Cube's products.")

# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "PCUBE-SMI",
    **{"pcube": pcube,
       "pcubeProducts": pcubeProducts,
       "pcubeModules": pcubeModules,
       "pcubeMgmt": pcubeMgmt,
       "pcubeWorkgroup": pcubeWorkgroup}
)
