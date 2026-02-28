# SNMP MIB module (CISCO-CONTENT-SERVICES-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-CONTENT-SERVICES-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:10:58 2026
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

ciscoContentServicesCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 581)
)
if mibBuilder.loadTexts:
    ciscoContentServicesCapability.setRevisions(
        ("2010-12-23 00:00",
         "2010-02-11 00:00",
         "2009-08-21 00:00",
         "2009-05-09 00:00")
    )
if mibBuilder.loadTexts:
    ciscoContentServicesCapability.setLastUpdated("201012230000Z")
if mibBuilder.loadTexts:
    ciscoContentServicesCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoContentServicesCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-csg@cisco.com")
if mibBuilder.loadTexts:
    ciscoContentServicesCapability.setDescription("Agent capabilities for CISCO-CONTENT-SERVICES-MIB")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoContentServicesCapabilityAdcV01R00 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 581, 1)
)
if mibBuilder.loadTexts:
    ciscoContentServicesCapabilityAdcV01R00.setProductRelease("Cisco IOS 12.4MF")
if mibBuilder.loadTexts:
    ciscoContentServicesCapabilityAdcV01R00.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoContentServicesCapabilityAdcV01R00.setDescription("Cisco Content Services MIB for AdControl capabilities")

ciscoContentServicesCapabilityCSG2R03 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 581, 2)
)
if mibBuilder.loadTexts:
    ciscoContentServicesCapabilityCSG2R03.setProductRelease("Cisco IOS 12.4(22)MD")
if mibBuilder.loadTexts:
    ciscoContentServicesCapabilityCSG2R03.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoContentServicesCapabilityCSG2R03.setDescription("Cisco Content Services MIB for CSG2 R3 capabilities")

ciscoContentServicesCapabilityCSG2R0305 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 581, 3)
)
if mibBuilder.loadTexts:
    ciscoContentServicesCapabilityCSG2R0305.setProductRelease("Cisco IOS 12.4(22)MDA")
if mibBuilder.loadTexts:
    ciscoContentServicesCapabilityCSG2R0305.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoContentServicesCapabilityCSG2R0305.setDescription("Added ciscoContentServicesCapabilityCSG2R0305 agent capabilities for Content Service Gateway version 3.5. This verion contains the statistics for Layer 7 protocols including Nbar protocol. Also added load statistical information related to Gx Events.")

ciscoContentServicesCapabilityCSG2R04 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 581, 4)
)
if mibBuilder.loadTexts:
    ciscoContentServicesCapabilityCSG2R04.setProductRelease("Cisco IOS 12.4(24)MD")
if mibBuilder.loadTexts:
    ciscoContentServicesCapabilityCSG2R04.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoContentServicesCapabilityCSG2R04.setDescription("Added ciscoContentServicesCapabilityCSG2R04 agent capabilities for Content Service Gateway 2 release 4. In addition to existing features, the release also provides the statistics of associated subscribers per billing plan.")

ciscoContentServicesCapabilityCSG2R06 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 581, 5)
)
if mibBuilder.loadTexts:
    ciscoContentServicesCapabilityCSG2R06.setProductRelease("Cisco IOS R6")
if mibBuilder.loadTexts:
    ciscoContentServicesCapabilityCSG2R06.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoContentServicesCapabilityCSG2R06.setDescription("Added ciscoContentServicesCapabilityCSG2R06 agent capabilities for Content Service Gateway 2 release 6. In addition to existing features, the release also provides 64 bit version of allowed and denial rate for load statistics.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-CONTENT-SERVICES-CAPABILITY",
    **{"ciscoContentServicesCapability": ciscoContentServicesCapability,
       "ciscoContentServicesCapabilityAdcV01R00": ciscoContentServicesCapabilityAdcV01R00,
       "ciscoContentServicesCapabilityCSG2R03": ciscoContentServicesCapabilityCSG2R03,
       "ciscoContentServicesCapabilityCSG2R0305": ciscoContentServicesCapabilityCSG2R0305,
       "ciscoContentServicesCapabilityCSG2R04": ciscoContentServicesCapabilityCSG2R04,
       "ciscoContentServicesCapabilityCSG2R06": ciscoContentServicesCapabilityCSG2R06}
)
