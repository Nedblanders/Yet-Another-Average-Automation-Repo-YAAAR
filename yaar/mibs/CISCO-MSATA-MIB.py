# SNMP MIB module (CISCO-MSATA-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-MSATA-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:52:17 2026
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

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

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

ciscoMsataMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 860)
)
if mibBuilder.loadTexts:
    ciscoMsataMIB.setRevisions(
        ("2019-01-09 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoMsataMIB.setLastUpdated("201901090000Z")
if mibBuilder.loadTexts:
    ciscoMsataMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoMsataMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-ir800@cisco.com")
if mibBuilder.loadTexts:
    ciscoMsataMIB.setDescription("As part of this enhancement, adding SNMP support for below 2 mSata parameters on the IR829M products: 1) Lifetime remaining (wear leveling) 2) Memory usage for the mSATA SSD This feature is supported in IR829M only. *** ABBREVIATIONS, ACRONYMS, AND SYMBOLS *** Wl - Wear Leveling of mSATA SSD")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoMsataMIBObjects_ObjectIdentity = ObjectIdentity
ciscoMsataMIBObjects = _CiscoMsataMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 860, 0)
)
_CiscoMsata_Type = OctetString
_CiscoMsata_Object = MibScalar
ciscoMsata = _CiscoMsata_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 860, 0, 1),
    _CiscoMsata_Type()
)
ciscoMsata.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoMsata.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMsata.setDescription("An entry containing the management information for a mSata parameters - Lifetime remaining and memory usage.")

# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-MSATA-MIB",
    **{"ciscoMsataMIB": ciscoMsataMIB,
       "ciscoMsataMIBObjects": ciscoMsataMIBObjects,
       "ciscoMsata": ciscoMsata}
)
