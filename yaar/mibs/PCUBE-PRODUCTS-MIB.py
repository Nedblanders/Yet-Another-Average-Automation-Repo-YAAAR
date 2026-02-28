# SNMP MIB module (PCUBE-PRODUCTS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\PCUBE-PRODUCTS.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:36:55 2026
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

(pcubeModules,
 pcubeProducts) = mibBuilder.importSymbols(
    "PCUBE-SMI",
    "pcubeModules",
    "pcubeProducts")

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

pcubeProductsMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 5655, 2, 2)
)
if mibBuilder.loadTexts:
    pcubeProductsMIB.setRevisions(
        ("2002-01-14 20:00",)
    )
if mibBuilder.loadTexts:
    pcubeProductsMIB.setLastUpdated("200201142000Z")
if mibBuilder.loadTexts:
    pcubeProductsMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    pcubeProductsMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-sce@cisco.com")
if mibBuilder.loadTexts:
    pcubeProductsMIB.setDescription("This module defines the object identifiers that are assigned to various hardware platforms, and hence are returned as values for sysObjectID.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_Sce100_ObjectIdentity = ObjectIdentity
sce100 = _Sce100_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 5655, 1, 1)
)
_Sce1000_ObjectIdentity = ObjectIdentity
sce1000 = _Sce1000_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 5655, 1, 2)
)
_Sce2000_ObjectIdentity = ObjectIdentity
sce2000 = _Sce2000_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 5655, 1, 3)
)

# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "PCUBE-PRODUCTS-MIB",
    **{"sce100": sce100,
       "sce1000": sce1000,
       "sce2000": sce2000,
       "pcubeProductsMIB": pcubeProductsMIB}
)
