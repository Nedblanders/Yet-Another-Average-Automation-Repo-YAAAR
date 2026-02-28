# SNMP MIB module (CISCO-NOTIFICATION-LOG-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-NOTIFICATION-LOG-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:53:51 2026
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
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

ciscoNotificationLogCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 463)
)
if mibBuilder.loadTexts:
    ciscoNotificationLogCapability.setRevisions(
        ("2008-12-18 00:00",
         "2007-01-22 00:00",
         "2005-11-29 00:00",
         "2005-11-18 00:00")
    )
if mibBuilder.loadTexts:
    ciscoNotificationLogCapability.setLastUpdated("200812180000Z")
if mibBuilder.loadTexts:
    ciscoNotificationLogCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoNotificationLogCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoNotificationLogCapability.setDescription("Agent capabilities for NOTIFICATION-LOG-MIB")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

cNotificationLogCapabilityV12R04 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 463, 1)
)
if mibBuilder.loadTexts:
    cNotificationLogCapabilityV12R04.setProductRelease("Cisco IOS 12.4")
if mibBuilder.loadTexts:
    cNotificationLogCapabilityV12R04.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cNotificationLogCapabilityV12R04.setDescription("NOTIFICATION-LOG-MIB capabilities")

cNotificationLogCapabilityV12R2S = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 463, 2)
)
if mibBuilder.loadTexts:
    cNotificationLogCapabilityV12R2S.setProductRelease("Cisco IOS 12.2S and 12.2S based releases")
if mibBuilder.loadTexts:
    cNotificationLogCapabilityV12R2S.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cNotificationLogCapabilityV12R2S.setDescription("NOTIFICATION-LOG-MIB capabilities")

cNotificationLogCapIOSXRV3R4CRS1 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 463, 3)
)
if mibBuilder.loadTexts:
    cNotificationLogCapIOSXRV3R4CRS1.setProductRelease("Cisco IOS XR 3.4 for CRS-1")
if mibBuilder.loadTexts:
    cNotificationLogCapIOSXRV3R4CRS1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cNotificationLogCapIOSXRV3R4CRS1.setDescription("NOTIFICATION-LOG-MIB capabilities")

cNotificationLogCapNXOSV04R0103 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 463, 4)
)
if mibBuilder.loadTexts:
    cNotificationLogCapNXOSV04R0103.setProductRelease("Cisco NX-OS 4.1(3) on MDS9000 and Nexus7000 Storage Switches")
if mibBuilder.loadTexts:
    cNotificationLogCapNXOSV04R0103.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cNotificationLogCapNXOSV04R0103.setDescription("NOTIFICATION-LOG-MIB capabilities")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-NOTIFICATION-LOG-CAPABILITY",
    **{"ciscoNotificationLogCapability": ciscoNotificationLogCapability,
       "cNotificationLogCapabilityV12R04": cNotificationLogCapabilityV12R04,
       "cNotificationLogCapabilityV12R2S": cNotificationLogCapabilityV12R2S,
       "cNotificationLogCapIOSXRV3R4CRS1": cNotificationLogCapIOSXRV3R4CRS1,
       "cNotificationLogCapNXOSV04R0103": cNotificationLogCapNXOSV04R0103}
)
