# SNMP MIB module (CISCO-SYSLOG-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SYSLOG-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:08:02 2026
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

ciscoSyslogCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 61)
)
if mibBuilder.loadTexts:
    ciscoSyslogCapability.setRevisions(
        ("2010-01-22 14:32",
         "2008-08-11 00:00",
         "2008-06-08 00:00",
         "2006-10-26 00:00",
         "2006-05-25 00:00",
         "2004-02-03 00:00")
    )
if mibBuilder.loadTexts:
    ciscoSyslogCapability.setLastUpdated("201001221432Z")
if mibBuilder.loadTexts:
    ciscoSyslogCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoSyslogCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoSyslogCapability.setDescription("The capabilities description of CISCO-SYSLOG-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoSyslogCapCatOSV08R0101 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 61, 1)
)
if mibBuilder.loadTexts:
    ciscoSyslogCapCatOSV08R0101.setProductRelease("Cisco CatOS 8.1(1).")
if mibBuilder.loadTexts:
    ciscoSyslogCapCatOSV08R0101.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSyslogCapCatOSV08R0101.setDescription("CISCO-SYSLOG-MIB capabilities.")

ciscoSyslogCapACSWV03R000 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 61, 2)
)
if mibBuilder.loadTexts:
    ciscoSyslogCapACSWV03R000.setProductRelease("""\
ACSW (Application Control Software) 3.0
 
                   for Application Control Engine(ACE)

                    Service Module.""")
if mibBuilder.loadTexts:
    ciscoSyslogCapACSWV03R000.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSyslogCapACSWV03R000.setDescription("CISCO-SYSLOG-MIB capabilities.")

ciscoSyslogCapCTSV100 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 61, 3)
)
if mibBuilder.loadTexts:
    ciscoSyslogCapCTSV100.setProductRelease("Cisco TelePresence System (CTS) 1.0.0.")
if mibBuilder.loadTexts:
    ciscoSyslogCapCTSV100.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSyslogCapCTSV100.setDescription("CISCO-SYSLOG-MIB capabilities.")

ciscoSyslogCapCTMV1000 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 61, 4)
)
if mibBuilder.loadTexts:
    ciscoSyslogCapCTMV1000.setProductRelease("Cisco TelePresence Manager (CTM) 1.0.0.0.")
if mibBuilder.loadTexts:
    ciscoSyslogCapCTMV1000.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSyslogCapCTMV1000.setDescription("CISCO-SYSLOG-MIB capabilities.")

ciscoSyslogCapc4710aceVA1R70 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 61, 5)
)
if mibBuilder.loadTexts:
    ciscoSyslogCapc4710aceVA1R70.setProductRelease("""\
ACSW (Application Control Software) A1(7)
                    for ACE 4710 Application Control Engine 
                    Appliance.""")
if mibBuilder.loadTexts:
    ciscoSyslogCapc4710aceVA1R70.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSyslogCapc4710aceVA1R70.setDescription("CISCO-SYSLOG-MIB capabilities.")

ciscoSyslogCapVqe = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 61, 6)
)
if mibBuilder.loadTexts:
    ciscoSyslogCapVqe.setProductRelease("VQE 3.5 release.")
if mibBuilder.loadTexts:
    ciscoSyslogCapVqe.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSyslogCapVqe.setDescription("CISCO-SYSLOG-MIB capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SYSLOG-CAPABILITY",
    **{"ciscoSyslogCapability": ciscoSyslogCapability,
       "ciscoSyslogCapCatOSV08R0101": ciscoSyslogCapCatOSV08R0101,
       "ciscoSyslogCapACSWV03R000": ciscoSyslogCapACSWV03R000,
       "ciscoSyslogCapCTSV100": ciscoSyslogCapCTSV100,
       "ciscoSyslogCapCTMV1000": ciscoSyslogCapCTMV1000,
       "ciscoSyslogCapc4710aceVA1R70": ciscoSyslogCapc4710aceVA1R70,
       "ciscoSyslogCapVqe": ciscoSyslogCapVqe}
)
