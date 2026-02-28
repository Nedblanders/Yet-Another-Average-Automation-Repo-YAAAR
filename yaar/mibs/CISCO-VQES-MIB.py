# SNMP MIB module (CISCO-VQES-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-VQES-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:17:21 2026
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

(InetAddress,
 InetAddressType,
 InetPortNumber) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType",
    "InetPortNumber")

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

(DateAndTime,
 DisplayString,
 PhysAddress,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoVqeSMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 942)
)
if mibBuilder.loadTexts:
    ciscoVqeSMIB.setRevisions(
        ("2010-01-14 11:10",)
    )
if mibBuilder.loadTexts:
    ciscoVqeSMIB.setLastUpdated("201002050000Z")
if mibBuilder.loadTexts:
    ciscoVqeSMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoVqeSMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: bxb-iptv-team@cisco.com")
if mibBuilder.loadTexts:
    ciscoVqeSMIB.setDescription("This MIB module defines a set of objects for monitoring the Visual Quality Experience Server (VQE-S) operational status. VQE-S receives the channel lineups from the VQE Channel Provisioning Tool. Each channel is uniquely identified with a Service Delivery Protocol (SDP) description, including: - IP multicast address - Real-Time Protocol (RTP) port number - Real-Time Control Protocol (RTCP) port number - Unicast feedback target address - RTP and RTCP port numbers VQE-S supports Error Repair (ER) and Rapid Channel Change (RCC) technologies to improve the delivery of IPTV video services. When a VQE client (VQE-C) notices a missing packet or a group of missing packets, it sends an RTCP Feedback Generic NACK to the VQE-S. The VQE-S looks into its cache, and if it has any of the requested packets, it sends them immediately to the VQE-C as RTP retransmission repair packets. When the VQE-C detects a channel change, it immediately sends an RTCP Picture Loss Indication (PLI) NACK to the VQE-S to request the information for the VQE-C to recover its picture. Both ER and RCC are unicast retransmissions. ")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoVqeSMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoVqeSMIBNotifs = _CiscoVqeSMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 942, 0)
)
_CiscoVqeSMIBObjects_ObjectIdentity = ObjectIdentity
ciscoVqeSMIBObjects = _CiscoVqeSMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 942, 1)
)
_CvqsControlInfo_ObjectIdentity = ObjectIdentity
cvqsControlInfo = _CvqsControlInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 942, 1, 1)
)


class _CvqsNotificationsEnable_Type(TruthValue):
    """Custom type cvqsNotificationsEnable based on TruthValue"""
    defaultValue = 2


_CvqsNotificationsEnable_Type.__name__ = "TruthValue"
_CvqsNotificationsEnable_Object = MibScalar
cvqsNotificationsEnable = _CvqsNotificationsEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 942, 1, 1, 1),
    _CvqsNotificationsEnable_Type()
)
cvqsNotificationsEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvqsNotificationsEnable.setStatus("current")
if mibBuilder.loadTexts:
    cvqsNotificationsEnable.setDescription("This object specifies whether cvqsChannelUp and cvqsChannelDown notifications will be generated or not. A false value will prevent these notifications from being generated.")
_CvqsChannelInfo_ObjectIdentity = ObjectIdentity
cvqsChannelInfo = _CvqsChannelInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 942, 1, 2)
)
_CvqsNumberofChannels_Type = Gauge32
_CvqsNumberofChannels_Object = MibScalar
cvqsNumberofChannels = _CvqsNumberofChannels_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 942, 1, 2, 1),
    _CvqsNumberofChannels_Type()
)
cvqsNumberofChannels.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvqsNumberofChannels.setStatus("current")
if mibBuilder.loadTexts:
    cvqsNumberofChannels.setDescription("This object indicates total number of channels in the channel lineup configuration.")
_CvqsActiveChannels_Type = Gauge32
_CvqsActiveChannels_Object = MibScalar
cvqsActiveChannels = _CvqsActiveChannels_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 942, 1, 2, 2),
    _CvqsActiveChannels_Type()
)
cvqsActiveChannels.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvqsActiveChannels.setStatus("current")
if mibBuilder.loadTexts:
    cvqsActiveChannels.setDescription("This object indicates total number of channels successfully parsed from the channel lineup.")
_CvqsLastUpdatedTime_Type = DateAndTime
_CvqsLastUpdatedTime_Object = MibScalar
cvqsLastUpdatedTime = _CvqsLastUpdatedTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 942, 1, 2, 3),
    _CvqsLastUpdatedTime_Type()
)
cvqsLastUpdatedTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvqsLastUpdatedTime.setStatus("current")
if mibBuilder.loadTexts:
    cvqsLastUpdatedTime.setDescription("This object indicates the time when the channel lineup was last updated.")
_CvqsChannelTable_Object = MibTable
cvqsChannelTable = _CvqsChannelTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 942, 1, 2, 4)
)
if mibBuilder.loadTexts:
    cvqsChannelTable.setStatus("current")
if mibBuilder.loadTexts:
    cvqsChannelTable.setDescription("This table contains the list of channels (i.e., the channel lineup) this VQE-S is servicing.")
_CvqsChannelTableEntry_Object = MibTableRow
cvqsChannelTableEntry = _CvqsChannelTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 942, 1, 2, 4, 1)
)
cvqsChannelTableEntry.setIndexNames(
    (0, "CISCO-VQES-MIB", "cvqsChannelIndex"),
)
if mibBuilder.loadTexts:
    cvqsChannelTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvqsChannelTableEntry.setDescription("This entry contains information about one channel seviced by the VQE-S system. The entry is created and removed via the Net-SNMP cache helper.")


class _CvqsChannelIndex_Type(Unsigned32):
    """Custom type cvqsChannelIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CvqsChannelIndex_Type.__name__ = "Unsigned32"
_CvqsChannelIndex_Object = MibTableColumn
cvqsChannelIndex = _CvqsChannelIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 942, 1, 2, 4, 1, 1),
    _CvqsChannelIndex_Type()
)
cvqsChannelIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cvqsChannelIndex.setStatus("current")
if mibBuilder.loadTexts:
    cvqsChannelIndex.setDescription("An arbitrary integer-value that uniquely identifies this channel.")
_CvqsChannelMulticastIPType_Type = InetAddressType
_CvqsChannelMulticastIPType_Object = MibTableColumn
cvqsChannelMulticastIPType = _CvqsChannelMulticastIPType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 942, 1, 2, 4, 1, 2),
    _CvqsChannelMulticastIPType_Type()
)
cvqsChannelMulticastIPType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvqsChannelMulticastIPType.setStatus("current")
if mibBuilder.loadTexts:
    cvqsChannelMulticastIPType.setDescription("This object indicates the address type of channel multicast IP address.")
_CvqsChannelMulticastIPAddr_Type = InetAddress
_CvqsChannelMulticastIPAddr_Object = MibTableColumn
cvqsChannelMulticastIPAddr = _CvqsChannelMulticastIPAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 942, 1, 2, 4, 1, 3),
    _CvqsChannelMulticastIPAddr_Type()
)
cvqsChannelMulticastIPAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvqsChannelMulticastIPAddr.setStatus("current")
if mibBuilder.loadTexts:
    cvqsChannelMulticastIPAddr.setDescription("This object indicates the channel's multicast IP address.")
_CvqsChannelMulticastPort_Type = InetPortNumber
_CvqsChannelMulticastPort_Object = MibTableColumn
cvqsChannelMulticastPort = _CvqsChannelMulticastPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 942, 1, 2, 4, 1, 4),
    _CvqsChannelMulticastPort_Type()
)
cvqsChannelMulticastPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvqsChannelMulticastPort.setStatus("current")
if mibBuilder.loadTexts:
    cvqsChannelMulticastPort.setDescription("This object indicates the channel's multicast port number.")


class _CvqsChannelStatus_Type(Integer32):
    """Custom type cvqsChannelStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("active", 1),
          ("inactive", 2),
          ("inoperative", 3))
    )


_CvqsChannelStatus_Type.__name__ = "Integer32"
_CvqsChannelStatus_Object = MibTableColumn
cvqsChannelStatus = _CvqsChannelStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 942, 1, 2, 4, 1, 5),
    _CvqsChannelStatus_Type()
)
cvqsChannelStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvqsChannelStatus.setStatus("current")
if mibBuilder.loadTexts:
    cvqsChannelStatus.setDescription("This object indicates the current status of this channel.")
_CvqsChannelMemberPopulation_Type = Gauge32
_CvqsChannelMemberPopulation_Object = MibTableColumn
cvqsChannelMemberPopulation = _CvqsChannelMemberPopulation_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 942, 1, 2, 4, 1, 6),
    _CvqsChannelMemberPopulation_Type()
)
cvqsChannelMemberPopulation.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvqsChannelMemberPopulation.setStatus("current")
if mibBuilder.loadTexts:
    cvqsChannelMemberPopulation.setDescription("This object indicates the number of VQE clients listening to this channel.")
_CvqsErrorRepair_ObjectIdentity = ObjectIdentity
cvqsErrorRepair = _CvqsErrorRepair_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 942, 1, 3)
)
_CvqsTotalReceivedERMsgs_Type = Counter64
_CvqsTotalReceivedERMsgs_Object = MibScalar
cvqsTotalReceivedERMsgs = _CvqsTotalReceivedERMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 942, 1, 3, 1),
    _CvqsTotalReceivedERMsgs_Type()
)
cvqsTotalReceivedERMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvqsTotalReceivedERMsgs.setStatus("current")
if mibBuilder.loadTexts:
    cvqsTotalReceivedERMsgs.setUnits("ER requests")
if mibBuilder.loadTexts:
    cvqsTotalReceivedERMsgs.setDescription("This object indicates the total number of requests for ER (Generic NACK RTCP) messages received.")
_CvqsTotalReceivedInvalidERMsgs_Type = Counter64
_CvqsTotalReceivedInvalidERMsgs_Object = MibScalar
cvqsTotalReceivedInvalidERMsgs = _CvqsTotalReceivedInvalidERMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 942, 1, 3, 2),
    _CvqsTotalReceivedInvalidERMsgs_Type()
)
cvqsTotalReceivedInvalidERMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvqsTotalReceivedInvalidERMsgs.setStatus("current")
if mibBuilder.loadTexts:
    cvqsTotalReceivedInvalidERMsgs.setUnits("ER requests")
if mibBuilder.loadTexts:
    cvqsTotalReceivedInvalidERMsgs.setDescription("This object indicates the number of requests for ER (Generic NACK RTCP messages) received that were invalid.")
_CvqsTotalReceivedERPkts_Type = Counter64
_CvqsTotalReceivedERPkts_Object = MibScalar
cvqsTotalReceivedERPkts = _CvqsTotalReceivedERPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 942, 1, 3, 3),
    _CvqsTotalReceivedERPkts_Type()
)
cvqsTotalReceivedERPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvqsTotalReceivedERPkts.setStatus("current")
if mibBuilder.loadTexts:
    cvqsTotalReceivedERPkts.setUnits("ER packets")
if mibBuilder.loadTexts:
    cvqsTotalReceivedERPkts.setDescription("This object indicates the total number of RTP packets requested for retransmission.")
_CvqsTotalSentERPkts_Type = Counter64
_CvqsTotalSentERPkts_Object = MibScalar
cvqsTotalSentERPkts = _CvqsTotalSentERPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 942, 1, 3, 4),
    _CvqsTotalSentERPkts_Type()
)
cvqsTotalSentERPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvqsTotalSentERPkts.setStatus("current")
if mibBuilder.loadTexts:
    cvqsTotalSentERPkts.setUnits("ER packets")
if mibBuilder.loadTexts:
    cvqsTotalSentERPkts.setDescription("This object indicates the total number of retransmitted RTP packets.")
_CvqsRCC_ObjectIdentity = ObjectIdentity
cvqsRCC = _CvqsRCC_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 942, 1, 4)
)
_CvqsTotalReceivedRCCs_Type = Counter64
_CvqsTotalReceivedRCCs_Object = MibScalar
cvqsTotalReceivedRCCs = _CvqsTotalReceivedRCCs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 942, 1, 4, 1),
    _CvqsTotalReceivedRCCs_Type()
)
cvqsTotalReceivedRCCs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvqsTotalReceivedRCCs.setStatus("current")
if mibBuilder.loadTexts:
    cvqsTotalReceivedRCCs.setUnits("RCC requests")
if mibBuilder.loadTexts:
    cvqsTotalReceivedRCCs.setDescription("This object indicates the total number of RCC requests received by the VQE-S.")
_CvqsTotalAcceptedRCCs_Type = Counter64
_CvqsTotalAcceptedRCCs_Object = MibScalar
cvqsTotalAcceptedRCCs = _CvqsTotalAcceptedRCCs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 942, 1, 4, 2),
    _CvqsTotalAcceptedRCCs_Type()
)
cvqsTotalAcceptedRCCs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvqsTotalAcceptedRCCs.setStatus("current")
if mibBuilder.loadTexts:
    cvqsTotalAcceptedRCCs.setUnits("RCC requests")
if mibBuilder.loadTexts:
    cvqsTotalAcceptedRCCs.setDescription("This object indicates the total number of RCC requests accepted by the VQE-S.")
_CvqsTotalRefusedRCCs_Type = Counter64
_CvqsTotalRefusedRCCs_Object = MibScalar
cvqsTotalRefusedRCCs = _CvqsTotalRefusedRCCs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 942, 1, 4, 3),
    _CvqsTotalRefusedRCCs_Type()
)
cvqsTotalRefusedRCCs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvqsTotalRefusedRCCs.setStatus("current")
if mibBuilder.loadTexts:
    cvqsTotalRefusedRCCs.setUnits("RCC requests")
if mibBuilder.loadTexts:
    cvqsTotalRefusedRCCs.setDescription("This object indicates the total number of RCC requests not accepted by the VQE-S.")
_CvqsCapacity_ObjectIdentity = ObjectIdentity
cvqsCapacity = _CvqsCapacity_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 942, 1, 5)
)
_CvqsTotalRTCPReceivers_Type = Gauge32
_CvqsTotalRTCPReceivers_Object = MibScalar
cvqsTotalRTCPReceivers = _CvqsTotalRTCPReceivers_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 942, 1, 5, 1),
    _CvqsTotalRTCPReceivers_Type()
)
cvqsTotalRTCPReceivers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvqsTotalRTCPReceivers.setStatus("current")
if mibBuilder.loadTexts:
    cvqsTotalRTCPReceivers.setUnits("RTCP receivers")
if mibBuilder.loadTexts:
    cvqsTotalRTCPReceivers.setDescription("This object indicates the number of currently active RTCP receivers.")
_CvqsRejectedRTCPs_Type = Counter64
_CvqsRejectedRTCPs_Object = MibScalar
cvqsRejectedRTCPs = _CvqsRejectedRTCPs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 942, 1, 5, 2),
    _CvqsRejectedRTCPs_Type()
)
cvqsRejectedRTCPs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvqsRejectedRTCPs.setStatus("current")
if mibBuilder.loadTexts:
    cvqsRejectedRTCPs.setUnits("RTCP packets")
if mibBuilder.loadTexts:
    cvqsRejectedRTCPs.setDescription("This object indicates the number of received RTCP packets (ER requests, RCC requests or Receiver Reports) rejected by the VQE-S due to active RTCP receivers in VQE-S reaching their limit of accepting RTCP requests.")
_CvqsRejectedERs_Type = Counter64
_CvqsRejectedERs_Object = MibScalar
cvqsRejectedERs = _CvqsRejectedERs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 942, 1, 5, 3),
    _CvqsRejectedERs_Type()
)
cvqsRejectedERs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvqsRejectedERs.setStatus("current")
if mibBuilder.loadTexts:
    cvqsRejectedERs.setUnits("ER requests")
if mibBuilder.loadTexts:
    cvqsRejectedERs.setDescription("This object indicates the number of received ER requests rejected by the VQE-S due to VQE-S reaching its limit of accepting ER requests.")
_CvqsRejectedRCCs_Type = Counter64
_CvqsRejectedRCCs_Object = MibScalar
cvqsRejectedRCCs = _CvqsRejectedRCCs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 942, 1, 5, 4),
    _CvqsRejectedRCCs_Type()
)
cvqsRejectedRCCs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvqsRejectedRCCs.setStatus("current")
if mibBuilder.loadTexts:
    cvqsRejectedRCCs.setUnits("RCC requests")
if mibBuilder.loadTexts:
    cvqsRejectedRCCs.setDescription("This object indicates the number of received RCC requests rejected by the VQE-S due to VQE-S reaching its limit of accepting RCC requests.")
_CiscoVqeSMIBConform_ObjectIdentity = ObjectIdentity
ciscoVqeSMIBConform = _CiscoVqeSMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 942, 2)
)
_CvqsMIBCompliances_ObjectIdentity = ObjectIdentity
cvqsMIBCompliances = _CvqsMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 942, 2, 1)
)
_CvqsMIBGroups_ObjectIdentity = ObjectIdentity
cvqsMIBGroups = _CvqsMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 942, 2, 2)
)

# Managed Objects groups

ciscoVqeSControlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 942, 2, 2, 1)
)
ciscoVqeSControlGroup.setObjects(
    ("CISCO-VQES-MIB", "cvqsNotificationsEnable")
)
if mibBuilder.loadTexts:
    ciscoVqeSControlGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVqeSControlGroup.setDescription("A collection of objects providing the VQE-S control information.")

ciscoVqeSChannelGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 942, 2, 2, 2)
)
ciscoVqeSChannelGroup.setObjects(
      *(("CISCO-VQES-MIB", "cvqsNumberofChannels"),
        ("CISCO-VQES-MIB", "cvqsActiveChannels"),
        ("CISCO-VQES-MIB", "cvqsLastUpdatedTime"),
        ("CISCO-VQES-MIB", "cvqsChannelMulticastIPType"),
        ("CISCO-VQES-MIB", "cvqsChannelMulticastIPAddr"),
        ("CISCO-VQES-MIB", "cvqsChannelMulticastPort"),
        ("CISCO-VQES-MIB", "cvqsChannelStatus"),
        ("CISCO-VQES-MIB", "cvqsChannelMemberPopulation"))
)
if mibBuilder.loadTexts:
    ciscoVqeSChannelGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVqeSChannelGroup.setDescription("A collection of objects providing the VQE-S channel information.")

ciscoVqeSERGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 942, 2, 2, 3)
)
ciscoVqeSERGroup.setObjects(
      *(("CISCO-VQES-MIB", "cvqsTotalReceivedERMsgs"),
        ("CISCO-VQES-MIB", "cvqsTotalReceivedInvalidERMsgs"),
        ("CISCO-VQES-MIB", "cvqsTotalReceivedERPkts"),
        ("CISCO-VQES-MIB", "cvqsTotalSentERPkts"))
)
if mibBuilder.loadTexts:
    ciscoVqeSERGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVqeSERGroup.setDescription("A collection of objects providing the VQE-S Error Repair information.")

ciscoVqeSRCCGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 942, 2, 2, 4)
)
ciscoVqeSRCCGroup.setObjects(
      *(("CISCO-VQES-MIB", "cvqsTotalReceivedRCCs"),
        ("CISCO-VQES-MIB", "cvqsTotalAcceptedRCCs"),
        ("CISCO-VQES-MIB", "cvqsTotalRefusedRCCs"))
)
if mibBuilder.loadTexts:
    ciscoVqeSRCCGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVqeSRCCGroup.setDescription("A collection of objects providing the VQE-S Rapid Channel Change information.")

ciscoVqeSCapacityGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 942, 2, 2, 5)
)
ciscoVqeSCapacityGroup.setObjects(
      *(("CISCO-VQES-MIB", "cvqsTotalRTCPReceivers"),
        ("CISCO-VQES-MIB", "cvqsRejectedRTCPs"),
        ("CISCO-VQES-MIB", "cvqsRejectedERs"),
        ("CISCO-VQES-MIB", "cvqsRejectedRCCs"))
)
if mibBuilder.loadTexts:
    ciscoVqeSCapacityGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVqeSCapacityGroup.setDescription("A collection of objects providing the VQE-S Capacity information.")


# Notification objects

cvqsChannelUp = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 942, 0, 1)
)
cvqsChannelUp.setObjects(
      *(("CISCO-VQES-MIB", "cvqsChannelMulticastIPType"),
        ("CISCO-VQES-MIB", "cvqsChannelMulticastIPAddr"),
        ("CISCO-VQES-MIB", "cvqsChannelMulticastPort"))
)
if mibBuilder.loadTexts:
    cvqsChannelUp.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cvqsChannelUp.setDescription("This notification indicates that a VQE-S channel status is changed to ACTIVE.")

cvqsChannelDown = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 942, 0, 2)
)
cvqsChannelDown.setObjects(
      *(("CISCO-VQES-MIB", "cvqsChannelMulticastIPType"),
        ("CISCO-VQES-MIB", "cvqsChannelMulticastIPAddr"),
        ("CISCO-VQES-MIB", "cvqsChannelMulticastPort"))
)
if mibBuilder.loadTexts:
    cvqsChannelDown.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cvqsChannelDown.setDescription("This notification indicates that a VQE-S channel status is changed to INACTIVE or INOPERATIVE.")


# Notifications groups

ciscoVqeSNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 942, 2, 2, 6)
)
ciscoVqeSNotifGroup.setObjects(
      *(("CISCO-VQES-MIB", "cvqsChannelUp"),
        ("CISCO-VQES-MIB", "cvqsChannelDown"))
)
if mibBuilder.loadTexts:
    ciscoVqeSNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoVqeSNotifGroup.setDescription("This group contains the collection of all the notifications for a Cisco VQE-S Entity.")


# Agent capabilities


# Module compliance

cvqsMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 942, 2, 1, 1)
)
cvqsMIBCompliance.setObjects(
      *(("CISCO-VQES-MIB", "ciscoVqeSControlGroup"),
        ("CISCO-VQES-MIB", "ciscoVqeSChannelGroup"),
        ("CISCO-VQES-MIB", "ciscoVqeSERGroup"),
        ("CISCO-VQES-MIB", "ciscoVqeSRCCGroup"),
        ("CISCO-VQES-MIB", "ciscoVqeSCapacityGroup"),
        ("CISCO-VQES-MIB", "ciscoVqeSNotifGroup"))
)
if mibBuilder.loadTexts:
    cvqsMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cvqsMIBCompliance.setDescription("The compliance statement for entities which implement this MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-VQES-MIB",
    **{"ciscoVqeSMIB": ciscoVqeSMIB,
       "ciscoVqeSMIBNotifs": ciscoVqeSMIBNotifs,
       "cvqsChannelUp": cvqsChannelUp,
       "cvqsChannelDown": cvqsChannelDown,
       "ciscoVqeSMIBObjects": ciscoVqeSMIBObjects,
       "cvqsControlInfo": cvqsControlInfo,
       "cvqsNotificationsEnable": cvqsNotificationsEnable,
       "cvqsChannelInfo": cvqsChannelInfo,
       "cvqsNumberofChannels": cvqsNumberofChannels,
       "cvqsActiveChannels": cvqsActiveChannels,
       "cvqsLastUpdatedTime": cvqsLastUpdatedTime,
       "cvqsChannelTable": cvqsChannelTable,
       "cvqsChannelTableEntry": cvqsChannelTableEntry,
       "cvqsChannelIndex": cvqsChannelIndex,
       "cvqsChannelMulticastIPType": cvqsChannelMulticastIPType,
       "cvqsChannelMulticastIPAddr": cvqsChannelMulticastIPAddr,
       "cvqsChannelMulticastPort": cvqsChannelMulticastPort,
       "cvqsChannelStatus": cvqsChannelStatus,
       "cvqsChannelMemberPopulation": cvqsChannelMemberPopulation,
       "cvqsErrorRepair": cvqsErrorRepair,
       "cvqsTotalReceivedERMsgs": cvqsTotalReceivedERMsgs,
       "cvqsTotalReceivedInvalidERMsgs": cvqsTotalReceivedInvalidERMsgs,
       "cvqsTotalReceivedERPkts": cvqsTotalReceivedERPkts,
       "cvqsTotalSentERPkts": cvqsTotalSentERPkts,
       "cvqsRCC": cvqsRCC,
       "cvqsTotalReceivedRCCs": cvqsTotalReceivedRCCs,
       "cvqsTotalAcceptedRCCs": cvqsTotalAcceptedRCCs,
       "cvqsTotalRefusedRCCs": cvqsTotalRefusedRCCs,
       "cvqsCapacity": cvqsCapacity,
       "cvqsTotalRTCPReceivers": cvqsTotalRTCPReceivers,
       "cvqsRejectedRTCPs": cvqsRejectedRTCPs,
       "cvqsRejectedERs": cvqsRejectedERs,
       "cvqsRejectedRCCs": cvqsRejectedRCCs,
       "ciscoVqeSMIBConform": ciscoVqeSMIBConform,
       "cvqsMIBCompliances": cvqsMIBCompliances,
       "cvqsMIBCompliance": cvqsMIBCompliance,
       "cvqsMIBGroups": cvqsMIBGroups,
       "ciscoVqeSControlGroup": ciscoVqeSControlGroup,
       "ciscoVqeSChannelGroup": ciscoVqeSChannelGroup,
       "ciscoVqeSERGroup": ciscoVqeSERGroup,
       "ciscoVqeSRCCGroup": ciscoVqeSRCCGroup,
       "ciscoVqeSCapacityGroup": ciscoVqeSCapacityGroup,
       "ciscoVqeSNotifGroup": ciscoVqeSNotifGroup}
)
