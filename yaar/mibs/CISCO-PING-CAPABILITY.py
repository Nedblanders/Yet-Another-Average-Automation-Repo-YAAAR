# SNMP MIB module (CISCO-PING-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-PING-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:56:16 2026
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

ciscoPingCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 36)
)
if mibBuilder.loadTexts:
    ciscoPingCapability.setRevisions(
        ("2006-03-15 00:00",
         "2004-06-14 00:00",
         "2004-01-19 00:00",
         "1994-08-18 00:00")
    )
if mibBuilder.loadTexts:
    ciscoPingCapability.setLastUpdated("200603150000Z")
if mibBuilder.loadTexts:
    ciscoPingCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoPingCapability.setContactInfo(" Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoPingCapability.setDescription("Agent capabilities for CISCO-PING-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoPingCapabilityV10R02 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 36, 1)
)
if mibBuilder.loadTexts:
    ciscoPingCapabilityV10R02.setProductRelease("Cisco IOS 10.2")
if mibBuilder.loadTexts:
    ciscoPingCapabilityV10R02.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoPingCapabilityV10R02.setDescription("Cisco Ping MIB capabilities.")

ciscoPingCapabilityCatOSV08R0301 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 36, 2)
)
if mibBuilder.loadTexts:
    ciscoPingCapabilityCatOSV08R0301.setProductRelease("Cisco CatOS 8.3(1).")
if mibBuilder.loadTexts:
    ciscoPingCapabilityCatOSV08R0301.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoPingCapabilityCatOSV08R0301.setDescription("CISCO-PING-MIB capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-PING-CAPABILITY",
    **{"ciscoPingCapability": ciscoPingCapability,
       "ciscoPingCapabilityV10R02": ciscoPingCapabilityV10R02,
       "ciscoPingCapabilityCatOSV08R0301": ciscoPingCapabilityCatOSV08R0301}
)
