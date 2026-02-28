# SNMP MIB module (CISCO-IMA-EXT-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IMA-EXT-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:35:43 2026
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

(MilliSeconds,) = mibBuilder.importSymbols(
    "IMA-MIB",
    "MilliSeconds")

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

ciscoImaExtCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 524)
)
if mibBuilder.loadTexts:
    ciscoImaExtCapability.setRevisions(
        ("2006-11-24 00:00",
         "2006-09-26 00:00",
         "2002-03-04 00:00")
    )
if mibBuilder.loadTexts:
    ciscoImaExtCapability.setLastUpdated("200611240000Z")
if mibBuilder.loadTexts:
    ciscoImaExtCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoImaExtCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoImaExtCapability.setDescription("Agent Capabilities for CISCO-IMA-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoImaExtAxsmeCapabilityV3R0 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 524, 1)
)
if mibBuilder.loadTexts:
    ciscoImaExtAxsmeCapabilityV3R0.setProductRelease("MGX8850 Release 3.0")
if mibBuilder.loadTexts:
    ciscoImaExtAxsmeCapabilityV3R0.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoImaExtAxsmeCapabilityV3R0.setDescription("Agent capabilities for CISCO-IMA-MIB for AXSME Service Module in MGX8850 Series.")

ciscoImaExtAxsmeCapabilityV5R320 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 524, 2)
)
if mibBuilder.loadTexts:
    ciscoImaExtAxsmeCapabilityV5R320.setProductRelease("MGX8850 Release 5.3.20")
if mibBuilder.loadTexts:
    ciscoImaExtAxsmeCapabilityV5R320.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoImaExtAxsmeCapabilityV5R320.setDescription("Agent capabilities for CISCO-IMA-MIB for AXSME Service Module in MGX8850 Series.")

ciscoImaExtCapabilityV5R320 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 524, 3)
)
if mibBuilder.loadTexts:
    ciscoImaExtCapabilityV5R320.setProductRelease("MGX8950  and MGX8850 Release 5.3.20")
if mibBuilder.loadTexts:
    ciscoImaExtCapabilityV5R320.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoImaExtCapabilityV5R320.setDescription("CISCO-IMA-MIB Capabilities for Service Module: MPSM155,MPSM16T1E1 and Processor Switch Module Enhanced (PXM1E) controller card.")

ciscoImaExtCapabilityV12R05 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 524, 4)
)
if mibBuilder.loadTexts:
    ciscoImaExtCapabilityV12R05.setProductRelease("IOS 12.5 for Cisco Access Routers and ISRs")
if mibBuilder.loadTexts:
    ciscoImaExtCapabilityV12R05.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoImaExtCapabilityV12R05.setDescription("Agent capabilities for Cisco 3700 Series Access Routers and 2800, 3800 Series Integrated Services Routers.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IMA-EXT-CAPABILITY",
    **{"ciscoImaExtCapability": ciscoImaExtCapability,
       "ciscoImaExtAxsmeCapabilityV3R0": ciscoImaExtAxsmeCapabilityV3R0,
       "ciscoImaExtAxsmeCapabilityV5R320": ciscoImaExtAxsmeCapabilityV5R320,
       "ciscoImaExtCapabilityV5R320": ciscoImaExtCapabilityV5R320,
       "ciscoImaExtCapabilityV12R05": ciscoImaExtCapabilityV12R05}
)
