# SNMP MIB module (CISCO-SYSTEM-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SYSTEM-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:08:17 2026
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

ciscoSystemCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 276)
)
if mibBuilder.loadTexts:
    ciscoSystemCapability.setRevisions(
        ("2008-07-02 00:00",
         "2007-07-31 00:00",
         "2003-09-15 00:00",
         "2002-03-06 00:00")
    )
if mibBuilder.loadTexts:
    ciscoSystemCapability.setLastUpdated("200807020000Z")
if mibBuilder.loadTexts:
    ciscoSystemCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoSystemCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com, cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoSystemCapability.setDescription("The Agent Capabilities for CISCO-SYSTEM-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoSystemCapabilityV2R00 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 276, 1)
)
if mibBuilder.loadTexts:
    ciscoSystemCapabilityV2R00.setProductRelease("""\
MGX8850 Release 2.00,
                         BPX SES Release 1.00""")
if mibBuilder.loadTexts:
    ciscoSystemCapabilityV2R00.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSystemCapabilityV2R00.setDescription("CISCO-SYSTEM-MIB capabilities.")

ciscoSystemCapCatOSV08R0101 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 276, 2)
)
if mibBuilder.loadTexts:
    ciscoSystemCapCatOSV08R0101.setProductRelease("Cisco CatOS 8.1(1).")
if mibBuilder.loadTexts:
    ciscoSystemCapCatOSV08R0101.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSystemCapCatOSV08R0101.setDescription("CISCO-SYSTEM-MIB capabilities.")

ciscoSystemCapabilityMGXV5R0500 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 276, 3)
)
if mibBuilder.loadTexts:
    ciscoSystemCapabilityMGXV5R0500.setProductRelease("MGX8850 5.5 Release")
if mibBuilder.loadTexts:
    ciscoSystemCapabilityMGXV5R0500.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSystemCapabilityMGXV5R0500.setDescription("CISCO-SYSTEM-MIB capabilities.")

ciscoSystemCapACSWV03R000 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 276, 4)
)
if mibBuilder.loadTexts:
    ciscoSystemCapACSWV03R000.setProductRelease("""\
ACSW (Application Control Software)
                    version 3.0(0)A1(2).""")
if mibBuilder.loadTexts:
    ciscoSystemCapACSWV03R000.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSystemCapACSWV03R000.setDescription("CISCO-SYSTEM-MIB capabilities.")

ciscoSystemCapc4710aceVA1R700 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 276, 5)
)
if mibBuilder.loadTexts:
    ciscoSystemCapc4710aceVA1R700.setProductRelease("""\
ACSW (Application Control Software) A1(7)
                    for ACE 4710 Application Control Engine Appliance.""")
if mibBuilder.loadTexts:
    ciscoSystemCapc4710aceVA1R700.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSystemCapc4710aceVA1R700.setDescription("CISCO-SYSTEM-MIB capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SYSTEM-CAPABILITY",
    **{"ciscoSystemCapability": ciscoSystemCapability,
       "ciscoSystemCapabilityV2R00": ciscoSystemCapabilityV2R00,
       "ciscoSystemCapCatOSV08R0101": ciscoSystemCapCatOSV08R0101,
       "ciscoSystemCapabilityMGXV5R0500": ciscoSystemCapabilityMGXV5R0500,
       "ciscoSystemCapACSWV03R000": ciscoSystemCapACSWV03R000,
       "ciscoSystemCapc4710aceVA1R700": ciscoSystemCapc4710aceVA1R700}
)
