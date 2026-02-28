# SNMP MIB module (CISCO-HC-ALARM-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-HC-ALARM-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:30:55 2026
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

(ciscoAgentCapability,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoAgentCapability")

(OwnerString,) = mibBuilder.importSymbols(
    "RMON-MIB",
    "OwnerString")

(AgentCapabilities,
 ModuleCompliance,
 NotificationGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "AgentCapabilities",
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
 StorageType,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "StorageType",
    "TextualConvention")


# MODULE-IDENTITY

ciscoHcAlarmCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 398)
)
if mibBuilder.loadTexts:
    ciscoHcAlarmCapability.setRevisions(
        ("2008-08-05 00:00",
         "2004-03-22 00:00")
    )
if mibBuilder.loadTexts:
    ciscoHcAlarmCapability.setLastUpdated("200808050000Z")
if mibBuilder.loadTexts:
    ciscoHcAlarmCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoHcAlarmCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoHcAlarmCapability.setDescription("The capabilities description of HC-ALARM-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoHcAlarmCapCatOSV08R0401 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 398, 1)
)
if mibBuilder.loadTexts:
    ciscoHcAlarmCapCatOSV08R0401.setProductRelease("Cisco CatOS 8.4(1).")
if mibBuilder.loadTexts:
    ciscoHcAlarmCapCatOSV08R0401.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoHcAlarmCapCatOSV08R0401.setDescription("HC-ALARM-MIB capabilities.")

ciscoHcAlarmCapNXOSV04R0101 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 398, 2)
)
if mibBuilder.loadTexts:
    ciscoHcAlarmCapNXOSV04R0101.setProductRelease("Cisco NX-OS 4.1(1) on MDS9000 Storage Switches.")
if mibBuilder.loadTexts:
    ciscoHcAlarmCapNXOSV04R0101.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoHcAlarmCapNXOSV04R0101.setDescription("HC-RMON-MIB capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-HC-ALARM-CAPABILITY",
    **{"ciscoHcAlarmCapability": ciscoHcAlarmCapability,
       "ciscoHcAlarmCapCatOSV08R0401": ciscoHcAlarmCapCatOSV08R0401,
       "ciscoHcAlarmCapNXOSV04R0101": ciscoHcAlarmCapNXOSV04R0101}
)
