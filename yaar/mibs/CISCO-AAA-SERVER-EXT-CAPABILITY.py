# SNMP MIB module (CISCO-AAA-SERVER-EXT-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-AAA-SERVER-EXT-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:05:01 2026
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

(TimeIntervalSec,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "TimeIntervalSec")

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

ciscoAAAServerExtCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 372)
)
if mibBuilder.loadTexts:
    ciscoAAAServerExtCapability.setRevisions(
        ("2008-06-16 00:00",
         "2006-02-21 00:00",
         "2004-08-24 00:00",
         "2003-11-22 00:00")
    )
if mibBuilder.loadTexts:
    ciscoAAAServerExtCapability.setLastUpdated("200806160000Z")
if mibBuilder.loadTexts:
    ciscoAAAServerExtCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoAAAServerExtCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-aaa@cisco.com")
if mibBuilder.loadTexts:
    ciscoAAAServerExtCapability.setDescription("Agent capabilities for CISCO-AAA-SERVER-EXT-MIB")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoAAAServerExtCapMDS13R1 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 372, 1)
)
if mibBuilder.loadTexts:
    ciscoAAAServerExtCapMDS13R1.setProductRelease("Cisco MDS 1.3(1)")
if mibBuilder.loadTexts:
    ciscoAAAServerExtCapMDS13R1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoAAAServerExtCapMDS13R1.setDescription("Cisco AAA Server MIB capabilities")

ciscoAAAServerExtCapMDS20R1 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 372, 2)
)
if mibBuilder.loadTexts:
    ciscoAAAServerExtCapMDS20R1.setProductRelease("Cisco MDS 2.0(1)")
if mibBuilder.loadTexts:
    ciscoAAAServerExtCapMDS20R1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoAAAServerExtCapMDS20R1.setDescription("Cisco AAA Server MIB capabilities")

ciscoAAAServerExtCapACSWV03R000 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 372, 3)
)
if mibBuilder.loadTexts:
    ciscoAAAServerExtCapACSWV03R000.setProductRelease("ACSW (Application Control Software) 3.0")
if mibBuilder.loadTexts:
    ciscoAAAServerExtCapACSWV03R000.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoAAAServerExtCapACSWV03R000.setDescription("Cisco AAA Server MIB capabilities")

ciscoAAAServerExtCapc4710aceVA1R700 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 372, 4)
)
if mibBuilder.loadTexts:
    ciscoAAAServerExtCapc4710aceVA1R700.setProductRelease("""\
ACSW (Application Control Software) A1(7)
                        for ACE 4710 Application Control Engine 
                        Appliance.""")
if mibBuilder.loadTexts:
    ciscoAAAServerExtCapc4710aceVA1R700.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoAAAServerExtCapc4710aceVA1R700.setDescription("Cisco AAA Server MIB capabilities")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-AAA-SERVER-EXT-CAPABILITY",
    **{"ciscoAAAServerExtCapability": ciscoAAAServerExtCapability,
       "ciscoAAAServerExtCapMDS13R1": ciscoAAAServerExtCapMDS13R1,
       "ciscoAAAServerExtCapMDS20R1": ciscoAAAServerExtCapMDS20R1,
       "ciscoAAAServerExtCapACSWV03R000": ciscoAAAServerExtCapACSWV03R000,
       "ciscoAAAServerExtCapc4710aceVA1R700": ciscoAAAServerExtCapc4710aceVA1R700}
)
