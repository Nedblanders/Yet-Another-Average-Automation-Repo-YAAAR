# SNMP MIB module (CISCO-GTP-DIRECTOR-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-GTP-DIRECTOR-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:30:28 2026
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

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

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
 PhysAddress,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoGtpDirectorMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 245)
)
if mibBuilder.loadTexts:
    ciscoGtpDirectorMIB.setRevisions(
        ("2001-09-13 14:00",)
    )
if mibBuilder.loadTexts:
    ciscoGtpDirectorMIB.setLastUpdated("200109131400Z")
if mibBuilder.loadTexts:
    ciscoGtpDirectorMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoGtpDirectorMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-gprs@cisco.com")
if mibBuilder.loadTexts:
    ciscoGtpDirectorMIB.setDescription("This MIB module defines objects that are used to manage GTP Director Module. In the GPRS network, the APN is the identifier that specifies where the user is connecting. The APN identifies whether the network is a corporate network or a service provider network. The APN comprises of two parts, the network id and the operator id. The Single Access point feature enables the service provider to add new access-points to the GGSN without having to provision the HLR. The requests are sent by the SGSN to the same virtual APN. A virtual APN is not associated with any actual physical network. The GGSN processes the request and forwards the packet to the appropriate access-point that is specified in the PCO. The Single APN feature is supported only in Cisco GGSNs. The purpose of the GTP-Director is to provide a mechanism for service providers using non-Cisco GGSN to use the Single APN feature. This would enable the service providers to add access-point to the network without having to provision the HLR. This will be transparent to the SGSN. The mobile user initiates a connection request to the SGSN. The access-point name specified in the request is the virtual APN. The GTP-Director would resolve the access-point name and forward the request to the appropriate GGSN (real GGSN). +==+ +===+ +====+ ==== +===+ +====+ +===+ |MS|--|BSS|--|SGSN|--|PLMN|--|GDM|--|GGSN|--Gi-|PDN| +==+ +===+ +====+ ==== +===+ +====+ +===+ | | | | +====+ | |___|GGSN|------Gi | +====+ | | | | +====+ +===+ |_____|GGSN|--Gi-|PDN| +====+ +===+ The GTP-Director also provides load balancing across GGSNs. The GTP-Director uses the round-robin mechanism for providing load balancing. The Cisco GGSNs may use the GTP-Director, but is not necessary as they can use IOS-SLB ( Server Load Balancing ). Acronyms and terms: APN Access Point Name BSS Base Staion Subsystem GDM GTP Director Module GGSN Gateway GPRS Support Node Gi Reference point between GPRS and an external packet data network GPRS General Packet Radio Service HLR Home Location Register NMS Network Management System PCO Protocol Configuration Options PDN Packet Data Network PDP Packet Data Protocol PLMN Public Land Mobile Network MS Mobile Station SGSN Serving GPRS Support Node TID Tunnel Identifier ")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoGtpDirectorMIBObjects_ObjectIdentity = ObjectIdentity
ciscoGtpDirectorMIBObjects = _CiscoGtpDirectorMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 245, 1)
)
_CgdConfigurations_ObjectIdentity = ObjectIdentity
cgdConfigurations = _CgdConfigurations_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 245, 1, 1)
)


class _CgdCreatePdpRequestInfoSaveTimer_Type(Unsigned32):
    """Custom type cgdCreatePdpRequestInfoSaveTimer based on Unsigned32"""
    defaultValue = 30

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CgdCreatePdpRequestInfoSaveTimer_Type.__name__ = "Unsigned32"
_CgdCreatePdpRequestInfoSaveTimer_Object = MibScalar
cgdCreatePdpRequestInfoSaveTimer = _CgdCreatePdpRequestInfoSaveTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 245, 1, 1, 1),
    _CgdCreatePdpRequestInfoSaveTimer_Type()
)
cgdCreatePdpRequestInfoSaveTimer.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgdCreatePdpRequestInfoSaveTimer.setStatus("current")
if mibBuilder.loadTexts:
    cgdCreatePdpRequestInfoSaveTimer.setUnits("seconds")
if mibBuilder.loadTexts:
    cgdCreatePdpRequestInfoSaveTimer.setDescription("When a GDM receives a request to create PDP, it processes and forwards the request to the GGSN and saves the information related to the request. This object defines the time during which the information is maintained by the GDM. Any subsequent retries by the SGSN within this time period will be forwarded to the same GGSN, but the timer will not be reset if a retry occurs before it has expired. ")
_CgdStatus_ObjectIdentity = ObjectIdentity
cgdStatus = _CgdStatus_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 245, 1, 2)
)
_CgdPendingPdps_Type = Gauge32
_CgdPendingPdps_Object = MibScalar
cgdPendingPdps = _CgdPendingPdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 245, 1, 2, 1),
    _CgdPendingPdps_Type()
)
cgdPendingPdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgdPendingPdps.setStatus("current")
if mibBuilder.loadTexts:
    cgdPendingPdps.setDescription("This object gives the number of create PDP requests whose connection retry timer has not expired. ")
_CgdStatistics_ObjectIdentity = ObjectIdentity
cgdStatistics = _CgdStatistics_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 245, 1, 3)
)
_CgdCreatePdpRequestFwded_Type = Counter32
_CgdCreatePdpRequestFwded_Object = MibScalar
cgdCreatePdpRequestFwded = _CgdCreatePdpRequestFwded_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 245, 1, 3, 1),
    _CgdCreatePdpRequestFwded_Type()
)
cgdCreatePdpRequestFwded.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgdCreatePdpRequestFwded.setStatus("current")
if mibBuilder.loadTexts:
    cgdCreatePdpRequestFwded.setDescription("This object gives the number of unique create PDP requests forwarded by the GDM to GGSN. This does not include the retransmissions. ")
_CgdTotalCreatePdpRequestFwded_Type = Counter32
_CgdTotalCreatePdpRequestFwded_Object = MibScalar
cgdTotalCreatePdpRequestFwded = _CgdTotalCreatePdpRequestFwded_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 245, 1, 3, 2),
    _CgdTotalCreatePdpRequestFwded_Type()
)
cgdTotalCreatePdpRequestFwded.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgdTotalCreatePdpRequestFwded.setStatus("current")
if mibBuilder.loadTexts:
    cgdTotalCreatePdpRequestFwded.setDescription("This object gives the total number of create PDP requests forwarded by the GDM to GGSN. This includes retransmissions too. ")
_CgdCreateRequestRejected_Type = Counter32
_CgdCreateRequestRejected_Object = MibScalar
cgdCreateRequestRejected = _CgdCreateRequestRejected_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 245, 1, 3, 3),
    _CgdCreateRequestRejected_Type()
)
cgdCreateRequestRejected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgdCreateRequestRejected.setStatus("current")
if mibBuilder.loadTexts:
    cgdCreateRequestRejected.setDescription("This object gives the total number of create PDP requests rejected by the GGSN. ")
_CgdTotalUnsupportedMessages_Type = Counter32
_CgdTotalUnsupportedMessages_Object = MibScalar
cgdTotalUnsupportedMessages = _CgdTotalUnsupportedMessages_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 245, 1, 3, 4),
    _CgdTotalUnsupportedMessages_Type()
)
cgdTotalUnsupportedMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgdTotalUnsupportedMessages.setStatus("current")
if mibBuilder.loadTexts:
    cgdTotalUnsupportedMessages.setDescription("GDM does not support any signalling message other than create PDP request. If the GDM receives any unsupported signalling message, it will not be forwarded to GGSN and will be dropped. This object gives the total number of unsupported signalling messages received by the GDM. ")
_CgdPdpRequestDropped_Type = Counter32
_CgdPdpRequestDropped_Object = MibScalar
cgdPdpRequestDropped = _CgdPdpRequestDropped_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 245, 1, 3, 5),
    _CgdPdpRequestDropped_Type()
)
cgdPdpRequestDropped.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgdPdpRequestDropped.setStatus("current")
if mibBuilder.loadTexts:
    cgdPdpRequestDropped.setDescription("This object gives the total number of PDP requests dropped by the GDM due to routing failures, which occur, if the GTP is unable to pass the packet to IP. ")
_CgdNotifMgmt_ObjectIdentity = ObjectIdentity
cgdNotifMgmt = _CgdNotifMgmt_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 245, 1, 4)
)


class _CgdNotifEnable_Type(TruthValue):
    """Custom type cgdNotifEnable based on TruthValue"""
    defaultValue = 2


_CgdNotifEnable_Type.__name__ = "TruthValue"
_CgdNotifEnable_Object = MibScalar
cgdNotifEnable = _CgdNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 245, 1, 4, 1),
    _CgdNotifEnable_Type()
)
cgdNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgdNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    cgdNotifEnable.setDescription("Indicates whether ciscoGtpDirectorNotifications notification will be sent when it is generated by the device. - 'true', will enable the device to send the notification. - 'false', will prevent the device from sending out the notification. ")


class _CgdNotifType_Type(Integer32):
    """Custom type cgdNotifType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("gdmServiceUp", 1),
          ("gdmServiceDown", 2))
    )


_CgdNotifType_Type.__name__ = "Integer32"
_CgdNotifType_Object = MibScalar
cgdNotifType = _CgdNotifType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 245, 1, 4, 2),
    _CgdNotifType_Type()
)
cgdNotifType.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cgdNotifType.setStatus("current")
if mibBuilder.loadTexts:
    cgdNotifType.setDescription("This object indicates the type of notification. ")
_CiscoGtpDirectorNotifPrefix_ObjectIdentity = ObjectIdentity
ciscoGtpDirectorNotifPrefix = _CiscoGtpDirectorNotifPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 245, 2)
)
_CiscoGtpDirectorNotifications_ObjectIdentity = ObjectIdentity
ciscoGtpDirectorNotifications = _CiscoGtpDirectorNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 245, 2, 0)
)
_CiscoGtpDirectorMIBConformance_ObjectIdentity = ObjectIdentity
ciscoGtpDirectorMIBConformance = _CiscoGtpDirectorMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 245, 3)
)
_CiscoGtpDirectorMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoGtpDirectorMIBCompliances = _CiscoGtpDirectorMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 245, 3, 1)
)
_CiscoGtpDirectorMIBGroups_ObjectIdentity = ObjectIdentity
ciscoGtpDirectorMIBGroups = _CiscoGtpDirectorMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 245, 3, 2)
)

# Managed Objects groups

ciscoGtpDirectorConfigurationsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 245, 3, 2, 1)
)
ciscoGtpDirectorConfigurationsGroup.setObjects(
    ("CISCO-GTP-DIRECTOR-MIB", "cgdCreatePdpRequestInfoSaveTimer")
)
if mibBuilder.loadTexts:
    ciscoGtpDirectorConfigurationsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGtpDirectorConfigurationsGroup.setDescription("A collection of GDM configuration objects. ")

ciscoGtpDirectorStatusGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 245, 3, 2, 2)
)
ciscoGtpDirectorStatusGroup.setObjects(
    ("CISCO-GTP-DIRECTOR-MIB", "cgdPendingPdps")
)
if mibBuilder.loadTexts:
    ciscoGtpDirectorStatusGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGtpDirectorStatusGroup.setDescription("A collection of GDM status. ")

ciscoGtpDirectorStatisticsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 245, 3, 2, 3)
)
ciscoGtpDirectorStatisticsGroup.setObjects(
      *(("CISCO-GTP-DIRECTOR-MIB", "cgdCreatePdpRequestFwded"),
        ("CISCO-GTP-DIRECTOR-MIB", "cgdTotalCreatePdpRequestFwded"),
        ("CISCO-GTP-DIRECTOR-MIB", "cgdCreateRequestRejected"),
        ("CISCO-GTP-DIRECTOR-MIB", "cgdTotalUnsupportedMessages"),
        ("CISCO-GTP-DIRECTOR-MIB", "cgdPdpRequestDropped"))
)
if mibBuilder.loadTexts:
    ciscoGtpDirectorStatisticsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGtpDirectorStatisticsGroup.setDescription("A collection of GDM Statistics. ")

ciscoGtpDirectorNotifMgmtGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 245, 3, 2, 4)
)
ciscoGtpDirectorNotifMgmtGroup.setObjects(
      *(("CISCO-GTP-DIRECTOR-MIB", "cgdNotifEnable"),
        ("CISCO-GTP-DIRECTOR-MIB", "cgdNotifType"))
)
if mibBuilder.loadTexts:
    ciscoGtpDirectorNotifMgmtGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGtpDirectorNotifMgmtGroup.setDescription(" A collection of objects related with notification management on GDM.")


# Notification objects

ciscoGtpDirectorNotification = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 245, 2, 0, 1)
)
ciscoGtpDirectorNotification.setObjects(
    ("CISCO-GTP-DIRECTOR-MIB", "cgdNotifType")
)
if mibBuilder.loadTexts:
    ciscoGtpDirectorNotification.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoGtpDirectorNotification.setDescription("This notification indicates the occurrence of a GDM related alarm. ")


# Notifications groups

ciscoGtpDirectorNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 245, 3, 2, 5)
)
ciscoGtpDirectorNotifGroup.setObjects(
    ("CISCO-GTP-DIRECTOR-MIB", "ciscoGtpDirectorNotification")
)
if mibBuilder.loadTexts:
    ciscoGtpDirectorNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoGtpDirectorNotifGroup.setDescription("A collection of notifications. ")


# Agent capabilities


# Module compliance

ciscoGtpDirectorMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 245, 3, 1, 1)
)
ciscoGtpDirectorMIBCompliance.setObjects(
      *(("CISCO-GTP-DIRECTOR-MIB", "ciscoGtpDirectorConfigurationsGroup"),
        ("CISCO-GTP-DIRECTOR-MIB", "ciscoGtpDirectorStatusGroup"),
        ("CISCO-GTP-DIRECTOR-MIB", "ciscoGtpDirectorStatisticsGroup"),
        ("CISCO-GTP-DIRECTOR-MIB", "ciscoGtpDirectorNotifMgmtGroup"),
        ("CISCO-GTP-DIRECTOR-MIB", "ciscoGtpDirectorNotifGroup"))
)
if mibBuilder.loadTexts:
    ciscoGtpDirectorMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoGtpDirectorMIBCompliance.setDescription("The compliance statements for entities which implement CISCO-GDM-MIB. ")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-GTP-DIRECTOR-MIB",
    **{"ciscoGtpDirectorMIB": ciscoGtpDirectorMIB,
       "ciscoGtpDirectorMIBObjects": ciscoGtpDirectorMIBObjects,
       "cgdConfigurations": cgdConfigurations,
       "cgdCreatePdpRequestInfoSaveTimer": cgdCreatePdpRequestInfoSaveTimer,
       "cgdStatus": cgdStatus,
       "cgdPendingPdps": cgdPendingPdps,
       "cgdStatistics": cgdStatistics,
       "cgdCreatePdpRequestFwded": cgdCreatePdpRequestFwded,
       "cgdTotalCreatePdpRequestFwded": cgdTotalCreatePdpRequestFwded,
       "cgdCreateRequestRejected": cgdCreateRequestRejected,
       "cgdTotalUnsupportedMessages": cgdTotalUnsupportedMessages,
       "cgdPdpRequestDropped": cgdPdpRequestDropped,
       "cgdNotifMgmt": cgdNotifMgmt,
       "cgdNotifEnable": cgdNotifEnable,
       "cgdNotifType": cgdNotifType,
       "ciscoGtpDirectorNotifPrefix": ciscoGtpDirectorNotifPrefix,
       "ciscoGtpDirectorNotifications": ciscoGtpDirectorNotifications,
       "ciscoGtpDirectorNotification": ciscoGtpDirectorNotification,
       "ciscoGtpDirectorMIBConformance": ciscoGtpDirectorMIBConformance,
       "ciscoGtpDirectorMIBCompliances": ciscoGtpDirectorMIBCompliances,
       "ciscoGtpDirectorMIBCompliance": ciscoGtpDirectorMIBCompliance,
       "ciscoGtpDirectorMIBGroups": ciscoGtpDirectorMIBGroups,
       "ciscoGtpDirectorConfigurationsGroup": ciscoGtpDirectorConfigurationsGroup,
       "ciscoGtpDirectorStatusGroup": ciscoGtpDirectorStatusGroup,
       "ciscoGtpDirectorStatisticsGroup": ciscoGtpDirectorStatisticsGroup,
       "ciscoGtpDirectorNotifMgmtGroup": ciscoGtpDirectorNotifMgmtGroup,
       "ciscoGtpDirectorNotifGroup": ciscoGtpDirectorNotifGroup}
)
