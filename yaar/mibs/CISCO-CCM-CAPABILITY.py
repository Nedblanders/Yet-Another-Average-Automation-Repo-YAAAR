# SNMP MIB module (CISCO-CCM-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-CCM-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:09:05 2026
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

ciscoCCMCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 211)
)
if mibBuilder.loadTexts:
    ciscoCCMCapability.setRevisions(
        ("2011-06-14 00:00",
         "2009-12-15 00:00",
         "2008-08-21 00:00",
         "2008-02-20 00:00",
         "2005-11-21 00:00",
         "2003-10-03 00:00",
         "2002-03-21 00:00",
         "2001-07-02 00:00",
         "2001-06-19 00:00")
    )
if mibBuilder.loadTexts:
    ciscoCCMCapability.setLastUpdated("201106140000Z")
if mibBuilder.loadTexts:
    ciscoCCMCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoCCMCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-selsius@cisco.com")
if mibBuilder.loadTexts:
    ciscoCCMCapability.setDescription("Agent capabilities for CISCO-CCM-MIB")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoCCMCapabilityV3R00 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 211, 1)
)
if mibBuilder.loadTexts:
    ciscoCCMCapabilityV3R00.setProductRelease("Cisco Call Manager 3.0")
if mibBuilder.loadTexts:
    ciscoCCMCapabilityV3R00.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCCMCapabilityV3R00.setDescription("Cisco Call Manager Agent capabilities")

ciscoCCMCapabilityV3R01 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 211, 2)
)
if mibBuilder.loadTexts:
    ciscoCCMCapabilityV3R01.setProductRelease("Cisco Call Manager 3.1")
if mibBuilder.loadTexts:
    ciscoCCMCapabilityV3R01.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCCMCapabilityV3R01.setDescription("Cisco Call Manager Agent capabilities")

ciscoCCMCapabilityV3R03 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 211, 3)
)
if mibBuilder.loadTexts:
    ciscoCCMCapabilityV3R03.setProductRelease("Cisco Call Manager 3.3")
if mibBuilder.loadTexts:
    ciscoCCMCapabilityV3R03.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    ciscoCCMCapabilityV3R03.setDescription("Cisco Call Manager Agent capabilities")

ciscoCCMCapabilityV3R03Rev1 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 211, 4)
)
if mibBuilder.loadTexts:
    ciscoCCMCapabilityV3R03Rev1.setProductRelease("Cisco Call Manager 3.3")
if mibBuilder.loadTexts:
    ciscoCCMCapabilityV3R03Rev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCCMCapabilityV3R03Rev1.setDescription("Cisco Call Manager Agent capabilities")

ciscoCCMCapabilityV4R00 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 211, 5)
)
if mibBuilder.loadTexts:
    ciscoCCMCapabilityV4R00.setProductRelease("Cisco Call Manager 4.0")
if mibBuilder.loadTexts:
    ciscoCCMCapabilityV4R00.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCCMCapabilityV4R00.setDescription("Cisco Call Manager Agent capabilities")

ciscoCCMCapabilityV5R00 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 211, 6)
)
if mibBuilder.loadTexts:
    ciscoCCMCapabilityV5R00.setProductRelease("Cisco Call Manager 5.0")
if mibBuilder.loadTexts:
    ciscoCCMCapabilityV5R00.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCCMCapabilityV5R00.setDescription("Cisco Call Manager Agent capabilities")

ciscoCCMCapabilityV7R00 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 211, 7)
)
if mibBuilder.loadTexts:
    ciscoCCMCapabilityV7R00.setProductRelease("Cisco Unified Communications Manager 7.0")
if mibBuilder.loadTexts:
    ciscoCCMCapabilityV7R00.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCCMCapabilityV7R00.setDescription("Cisco Unified Communications Manager Agent capabilities")

ciscoCCMCapabilityV7R01 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 211, 8)
)
if mibBuilder.loadTexts:
    ciscoCCMCapabilityV7R01.setProductRelease("Cisco Unified Communications Manager 7.1")
if mibBuilder.loadTexts:
    ciscoCCMCapabilityV7R01.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCCMCapabilityV7R01.setDescription("Cisco Unified Communications Manager Agent capabilities")

ciscoCCMCapabilityV8R00 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 211, 9)
)
if mibBuilder.loadTexts:
    ciscoCCMCapabilityV8R00.setProductRelease("Cisco Unified Communications Manager 8.0")
if mibBuilder.loadTexts:
    ciscoCCMCapabilityV8R00.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCCMCapabilityV8R00.setDescription("Cisco Unified Communications Manager Agent capabilities")

ciscoCCMCapabilityV8R05 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 211, 10)
)
if mibBuilder.loadTexts:
    ciscoCCMCapabilityV8R05.setProductRelease("Cisco Unified Communications Manager 8.5")
if mibBuilder.loadTexts:
    ciscoCCMCapabilityV8R05.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCCMCapabilityV8R05.setDescription("Cisco Unified Communications Manager Agent capabilities")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-CCM-CAPABILITY",
    **{"ciscoCCMCapability": ciscoCCMCapability,
       "ciscoCCMCapabilityV3R00": ciscoCCMCapabilityV3R00,
       "ciscoCCMCapabilityV3R01": ciscoCCMCapabilityV3R01,
       "ciscoCCMCapabilityV3R03": ciscoCCMCapabilityV3R03,
       "ciscoCCMCapabilityV3R03Rev1": ciscoCCMCapabilityV3R03Rev1,
       "ciscoCCMCapabilityV4R00": ciscoCCMCapabilityV4R00,
       "ciscoCCMCapabilityV5R00": ciscoCCMCapabilityV5R00,
       "ciscoCCMCapabilityV7R00": ciscoCCMCapabilityV7R00,
       "ciscoCCMCapabilityV7R01": ciscoCCMCapabilityV7R01,
       "ciscoCCMCapabilityV8R00": ciscoCCMCapabilityV8R00,
       "ciscoCCMCapabilityV8R05": ciscoCCMCapabilityV8R05}
)
