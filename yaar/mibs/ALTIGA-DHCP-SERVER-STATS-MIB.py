# SNMP MIB module (ALTIGA-DHCP-SERVER-STATS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\ALTIGA-DHCP-SERVER-STATS-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:03:37 2026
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

(alDhcpServerMibModule,) = mibBuilder.importSymbols(
    "ALTIGA-GLOBAL-REG",
    "alDhcpServerMibModule")

(alDhcpServerGroup,
 alStatsDhcpServer) = mibBuilder.importSymbols(
    "ALTIGA-MIB",
    "alDhcpServerGroup",
    "alStatsDhcpServer")

(ModuleCompliance,
 NotificationGroup,
 ObjectGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "ModuleCompliance",
    "NotificationGroup",
    "ObjectGroup")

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
 MacAddress,
 PhysAddress,
 RowStatus,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "RowStatus",
    "TextualConvention")


# MODULE-IDENTITY

altigaDhcpServerStatsMibModule = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 3076, 1, 1, 42, 2)
)
if mibBuilder.loadTexts:
    altigaDhcpServerStatsMibModule.setRevisions(
        ("2002-09-05 13:00",
         "2002-07-10 00:00")
    )
if mibBuilder.loadTexts:
    altigaDhcpServerStatsMibModule.setLastUpdated("200209051300Z")
if mibBuilder.loadTexts:
    altigaDhcpServerStatsMibModule.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    altigaDhcpServerStatsMibModule.setContactInfo("Cisco Systems 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-cvpn3000@cisco.com")
if mibBuilder.loadTexts:
    altigaDhcpServerStatsMibModule.setDescription("The Altiga DHCP Statistics Server MIB models counters and objects that are of management interest for DHCP. Acronyms The following acronyms are used in this document: DHCP: Dynamic Host Configuration Protocol MIB: Management Information Base ")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_AltigaDhcpServerStatsMibConformance_ObjectIdentity = ObjectIdentity
altigaDhcpServerStatsMibConformance = _AltigaDhcpServerStatsMibConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 3076, 1, 1, 42, 2, 1)
)
_AltigaDhcpServerStatsMibCompliances_ObjectIdentity = ObjectIdentity
altigaDhcpServerStatsMibCompliances = _AltigaDhcpServerStatsMibCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 3076, 1, 1, 42, 2, 1, 1)
)
_AlStatsDhcpServerGlobal_ObjectIdentity = ObjectIdentity
alStatsDhcpServerGlobal = _AlStatsDhcpServerGlobal_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 37, 1)
)
_AlDhcpServerStatsActiveLeases_Type = Gauge32
_AlDhcpServerStatsActiveLeases_Object = MibScalar
alDhcpServerStatsActiveLeases = _AlDhcpServerStatsActiveLeases_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 37, 1, 1),
    _AlDhcpServerStatsActiveLeases_Type()
)
alDhcpServerStatsActiveLeases.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alDhcpServerStatsActiveLeases.setStatus("current")
if mibBuilder.loadTexts:
    alDhcpServerStatsActiveLeases.setDescription("The number of active DHCP leases.")
_AlDhcpServerStatsMaximumLeases_Type = Counter32
_AlDhcpServerStatsMaximumLeases_Object = MibScalar
alDhcpServerStatsMaximumLeases = _AlDhcpServerStatsMaximumLeases_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 37, 1, 2),
    _AlDhcpServerStatsMaximumLeases_Type()
)
alDhcpServerStatsMaximumLeases.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alDhcpServerStatsMaximumLeases.setStatus("current")
if mibBuilder.loadTexts:
    alDhcpServerStatsMaximumLeases.setDescription("The number of leases that were active at any one time.")
_AlDhcpServerStatsDiscoversRcvd_Type = Counter32
_AlDhcpServerStatsDiscoversRcvd_Object = MibScalar
alDhcpServerStatsDiscoversRcvd = _AlDhcpServerStatsDiscoversRcvd_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 37, 1, 3),
    _AlDhcpServerStatsDiscoversRcvd_Type()
)
alDhcpServerStatsDiscoversRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alDhcpServerStatsDiscoversRcvd.setStatus("current")
if mibBuilder.loadTexts:
    alDhcpServerStatsDiscoversRcvd.setDescription("The number of transmitted DHCPDISCOVER messages.")
_AlDhcpServerStatsOffersSent_Type = Counter32
_AlDhcpServerStatsOffersSent_Object = MibScalar
alDhcpServerStatsOffersSent = _AlDhcpServerStatsOffersSent_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 37, 1, 4),
    _AlDhcpServerStatsOffersSent_Type()
)
alDhcpServerStatsOffersSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alDhcpServerStatsOffersSent.setStatus("current")
if mibBuilder.loadTexts:
    alDhcpServerStatsOffersSent.setDescription("The number of received DHCPOFFER messages.")
_AlDhcpServerStatsAcksSent_Type = Counter32
_AlDhcpServerStatsAcksSent_Object = MibScalar
alDhcpServerStatsAcksSent = _AlDhcpServerStatsAcksSent_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 37, 1, 5),
    _AlDhcpServerStatsAcksSent_Type()
)
alDhcpServerStatsAcksSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alDhcpServerStatsAcksSent.setStatus("current")
if mibBuilder.loadTexts:
    alDhcpServerStatsAcksSent.setDescription("The number of received original (i.e. in the REQUESTING state) DHCPACK messages.")
_AlDhcpServerStatsNaksSent_Type = Counter32
_AlDhcpServerStatsNaksSent_Object = MibScalar
alDhcpServerStatsNaksSent = _AlDhcpServerStatsNaksSent_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 37, 1, 6),
    _AlDhcpServerStatsNaksSent_Type()
)
alDhcpServerStatsNaksSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alDhcpServerStatsNaksSent.setStatus("current")
if mibBuilder.loadTexts:
    alDhcpServerStatsNaksSent.setDescription("The number of received original (i.e. in the REQUESTING state) DHCPNAK messages.")
_AlDhcpServerStatsReqTimeouts_Type = Counter32
_AlDhcpServerStatsReqTimeouts_Object = MibScalar
alDhcpServerStatsReqTimeouts = _AlDhcpServerStatsReqTimeouts_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 37, 1, 7),
    _AlDhcpServerStatsReqTimeouts_Type()
)
alDhcpServerStatsReqTimeouts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alDhcpServerStatsReqTimeouts.setStatus("current")
if mibBuilder.loadTexts:
    alDhcpServerStatsReqTimeouts.setDescription("The number of request timeouts that occurred.")
_AlDhcpServerStatsSessTable_Object = MibTable
alDhcpServerStatsSessTable = _AlDhcpServerStatsSessTable_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 37, 2)
)
if mibBuilder.loadTexts:
    alDhcpServerStatsSessTable.setStatus("current")
if mibBuilder.loadTexts:
    alDhcpServerStatsSessTable.setDescription("List of active sessions.")
_AlDhcpServerStatsSessEntry_Object = MibTableRow
alDhcpServerStatsSessEntry = _AlDhcpServerStatsSessEntry_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 37, 2, 1)
)
alDhcpServerStatsSessEntry.setIndexNames(
    (0, "ALTIGA-DHCP-SERVER-STATS-MIB", "alDhcpServerStatsSessId"),
)
if mibBuilder.loadTexts:
    alDhcpServerStatsSessEntry.setStatus("current")
if mibBuilder.loadTexts:
    alDhcpServerStatsSessEntry.setDescription("An entry in the alDhcpServerStatsSessTable.")
_AlDhcpServerStatsSessRowStatus_Type = RowStatus
_AlDhcpServerStatsSessRowStatus_Object = MibTableColumn
alDhcpServerStatsSessRowStatus = _AlDhcpServerStatsSessRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 37, 2, 1, 1),
    _AlDhcpServerStatsSessRowStatus_Type()
)
alDhcpServerStatsSessRowStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    alDhcpServerStatsSessRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    alDhcpServerStatsSessRowStatus.setDescription("The status of this row. This can be used to delete the lease, but can not be used to create one.")
_AlDhcpServerStatsSessId_Type = Integer32
_AlDhcpServerStatsSessId_Object = MibTableColumn
alDhcpServerStatsSessId = _AlDhcpServerStatsSessId_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 37, 2, 1, 2),
    _AlDhcpServerStatsSessId_Type()
)
alDhcpServerStatsSessId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alDhcpServerStatsSessId.setStatus("current")
if mibBuilder.loadTexts:
    alDhcpServerStatsSessId.setDescription("The unique DHCP session ID used as the index for this row.")
_AlDhcpServerStatsSessIpAddr_Type = IpAddress
_AlDhcpServerStatsSessIpAddr_Object = MibTableColumn
alDhcpServerStatsSessIpAddr = _AlDhcpServerStatsSessIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 37, 2, 1, 3),
    _AlDhcpServerStatsSessIpAddr_Type()
)
alDhcpServerStatsSessIpAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alDhcpServerStatsSessIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    alDhcpServerStatsSessIpAddr.setDescription("The IP address of the remote client.")
_AlDhcpServerStatsSessLeaseExpire_Type = Gauge32
_AlDhcpServerStatsSessLeaseExpire_Object = MibTableColumn
alDhcpServerStatsSessLeaseExpire = _AlDhcpServerStatsSessLeaseExpire_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 37, 2, 1, 4),
    _AlDhcpServerStatsSessLeaseExpire_Type()
)
alDhcpServerStatsSessLeaseExpire.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alDhcpServerStatsSessLeaseExpire.setStatus("current")
if mibBuilder.loadTexts:
    alDhcpServerStatsSessLeaseExpire.setDescription("The remaining seconds until the current lease expires.")
_AlDhcpServerStatsSessMacAddr_Type = MacAddress
_AlDhcpServerStatsSessMacAddr_Object = MibTableColumn
alDhcpServerStatsSessMacAddr = _AlDhcpServerStatsSessMacAddr_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 37, 2, 1, 5),
    _AlDhcpServerStatsSessMacAddr_Type()
)
alDhcpServerStatsSessMacAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alDhcpServerStatsSessMacAddr.setStatus("current")
if mibBuilder.loadTexts:
    alDhcpServerStatsSessMacAddr.setDescription("MAC address of the client.")
_AlDhcpServerStatsSessHostName_Type = DisplayString
_AlDhcpServerStatsSessHostName_Object = MibTableColumn
alDhcpServerStatsSessHostName = _AlDhcpServerStatsSessHostName_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 37, 2, 1, 6),
    _AlDhcpServerStatsSessHostName_Type()
)
alDhcpServerStatsSessHostName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alDhcpServerStatsSessHostName.setStatus("current")
if mibBuilder.loadTexts:
    alDhcpServerStatsSessHostName.setDescription("Host Name of the client.")

# Managed Objects groups

altigaDhcpServerStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 1, 1, 37, 2)
)
altigaDhcpServerStatsGroup.setObjects(
      *(("ALTIGA-DHCP-SERVER-STATS-MIB", "alDhcpServerStatsActiveLeases"),
        ("ALTIGA-DHCP-SERVER-STATS-MIB", "alDhcpServerStatsMaximumLeases"),
        ("ALTIGA-DHCP-SERVER-STATS-MIB", "alDhcpServerStatsDiscoversRcvd"),
        ("ALTIGA-DHCP-SERVER-STATS-MIB", "alDhcpServerStatsOffersSent"),
        ("ALTIGA-DHCP-SERVER-STATS-MIB", "alDhcpServerStatsAcksSent"),
        ("ALTIGA-DHCP-SERVER-STATS-MIB", "alDhcpServerStatsNaksSent"),
        ("ALTIGA-DHCP-SERVER-STATS-MIB", "alDhcpServerStatsReqTimeouts"),
        ("ALTIGA-DHCP-SERVER-STATS-MIB", "alDhcpServerStatsSessRowStatus"),
        ("ALTIGA-DHCP-SERVER-STATS-MIB", "alDhcpServerStatsSessId"),
        ("ALTIGA-DHCP-SERVER-STATS-MIB", "alDhcpServerStatsSessIpAddr"),
        ("ALTIGA-DHCP-SERVER-STATS-MIB", "alDhcpServerStatsSessLeaseExpire"),
        ("ALTIGA-DHCP-SERVER-STATS-MIB", "alDhcpServerStatsSessMacAddr"),
        ("ALTIGA-DHCP-SERVER-STATS-MIB", "alDhcpServerStatsSessHostName"))
)
if mibBuilder.loadTexts:
    altigaDhcpServerStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    altigaDhcpServerStatsGroup.setDescription("The objects for the DHCP Server statistics.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

altigaDhcpServerStatsMibCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 3076, 1, 1, 42, 2, 1, 1, 1)
)
altigaDhcpServerStatsMibCompliance.setObjects(
    ("ALTIGA-DHCP-SERVER-STATS-MIB", "altigaDhcpServerStatsGroup")
)
if mibBuilder.loadTexts:
    altigaDhcpServerStatsMibCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    altigaDhcpServerStatsMibCompliance.setDescription("The compliance statement for agents which implement the Altiga DHCP Server Statistics MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "ALTIGA-DHCP-SERVER-STATS-MIB",
    **{"altigaDhcpServerStatsMibModule": altigaDhcpServerStatsMibModule,
       "altigaDhcpServerStatsMibConformance": altigaDhcpServerStatsMibConformance,
       "altigaDhcpServerStatsMibCompliances": altigaDhcpServerStatsMibCompliances,
       "altigaDhcpServerStatsMibCompliance": altigaDhcpServerStatsMibCompliance,
       "altigaDhcpServerStatsGroup": altigaDhcpServerStatsGroup,
       "alStatsDhcpServerGlobal": alStatsDhcpServerGlobal,
       "alDhcpServerStatsActiveLeases": alDhcpServerStatsActiveLeases,
       "alDhcpServerStatsMaximumLeases": alDhcpServerStatsMaximumLeases,
       "alDhcpServerStatsDiscoversRcvd": alDhcpServerStatsDiscoversRcvd,
       "alDhcpServerStatsOffersSent": alDhcpServerStatsOffersSent,
       "alDhcpServerStatsAcksSent": alDhcpServerStatsAcksSent,
       "alDhcpServerStatsNaksSent": alDhcpServerStatsNaksSent,
       "alDhcpServerStatsReqTimeouts": alDhcpServerStatsReqTimeouts,
       "alDhcpServerStatsSessTable": alDhcpServerStatsSessTable,
       "alDhcpServerStatsSessEntry": alDhcpServerStatsSessEntry,
       "alDhcpServerStatsSessRowStatus": alDhcpServerStatsSessRowStatus,
       "alDhcpServerStatsSessId": alDhcpServerStatsSessId,
       "alDhcpServerStatsSessIpAddr": alDhcpServerStatsSessIpAddr,
       "alDhcpServerStatsSessLeaseExpire": alDhcpServerStatsSessLeaseExpire,
       "alDhcpServerStatsSessMacAddr": alDhcpServerStatsSessMacAddr,
       "alDhcpServerStatsSessHostName": alDhcpServerStatsSessHostName}
)
