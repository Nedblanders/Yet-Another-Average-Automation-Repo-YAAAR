# SNMP MIB module (CISCO-CAS-IF-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-CAS-IF-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:08:34 2026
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

ciscoCasIfCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 122)
)
if mibBuilder.loadTexts:
    ciscoCasIfCapability.setRevisions(
        ("2009-12-04 00:00",
         "2004-08-10 00:00",
         "2003-12-03 00:00")
    )
if mibBuilder.loadTexts:
    ciscoCasIfCapability.setLastUpdated("200912040000Z")
if mibBuilder.loadTexts:
    ciscoCasIfCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoCasIfCapability.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-voice-gateway@cisco.com")
if mibBuilder.loadTexts:
    ciscoCasIfCapability.setDescription("The agent capabilities for CISCO-CAS-IF-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoCasIfCapabilityV5R000 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 122, 1)
)
if mibBuilder.loadTexts:
    ciscoCasIfCapabilityV5R000.setProductRelease("MGX8850 Release 5.0")
if mibBuilder.loadTexts:
    ciscoCasIfCapabilityV5R000.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCasIfCapabilityV5R000.setDescription("CISCO-CAS-IF-MIB Capabilities for Voice Switch Service Module(VXSM) in Release 5.0.0.")

ciscoCasIfCapabilityV5R015 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 122, 2)
)
if mibBuilder.loadTexts:
    ciscoCasIfCapabilityV5R015.setProductRelease("MGX8850 Release 5.0.15")
if mibBuilder.loadTexts:
    ciscoCasIfCapabilityV5R015.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCasIfCapabilityV5R015.setDescription("CISCO-CAS-IF-MIB Capabilities for Voice Switch Service Module(VXSM) in Release 5.0.15.")

ciscoCasIfCapabilityV12R04TPC3xxx = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 122, 3)
)
if mibBuilder.loadTexts:
    ciscoCasIfCapabilityV12R04TPC3xxx.setProductRelease("""\
CISCO IOS 12.4T for Integrate Service
                     Router (ISR) c2xxx and c3xxx platforms.""")
if mibBuilder.loadTexts:
    ciscoCasIfCapabilityV12R04TPC3xxx.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCasIfCapabilityV12R04TPC3xxx.setDescription("CISCO-CAS-IF-MIB Capabilities")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-CAS-IF-CAPABILITY",
    **{"ciscoCasIfCapability": ciscoCasIfCapability,
       "ciscoCasIfCapabilityV5R000": ciscoCasIfCapabilityV5R000,
       "ciscoCasIfCapabilityV5R015": ciscoCasIfCapabilityV5R015,
       "ciscoCasIfCapabilityV12R04TPC3xxx": ciscoCasIfCapabilityV12R04TPC3xxx}
)
