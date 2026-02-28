# SNMP MIB module (DOCS-LOADBALANCING-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\DOCS-LOADBALANCING-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:27:11 2026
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

(clabProjDocsis,) = mibBuilder.importSymbols(
    "CLAB-DEF-MIB",
    "clabProjDocsis")

(docsIfCmtsCmStatusEntry,
 docsIfCmtsCmStatusIndex) = mibBuilder.importSymbols(
    "DOCS-IF-MIB",
    "docsIfCmtsCmStatusEntry",
    "docsIfCmtsCmStatusIndex")

(InterfaceIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex")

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
 iso,
 zeroDotZero) = mibBuilder.importSymbols(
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
    "iso",
    "zeroDotZero")

(DisplayString,
 MacAddress,
 PhysAddress,
 RowPointer,
 RowStatus,
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "RowPointer",
    "RowStatus",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

docsLoadBalanceMib = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2)
)
if mibBuilder.loadTexts:
    docsLoadBalanceMib.setRevisions(
        ("2004-03-10 17:00",)
    )
if mibBuilder.loadTexts:
    docsLoadBalanceMib.setLastUpdated("200403101700Z")
if mibBuilder.loadTexts:
    docsLoadBalanceMib.setOrganization("Cable Television Laboratories, Inc")
if mibBuilder.loadTexts:
    docsLoadBalanceMib.setContactInfo(" Postal: Cable Television Laboratories, Inc. 400 Centennial Parkway Louisville, Colorado 80027-1266 U.S.A. Phone: +1 303-661-9100 Fax: +1 303-661-9199 E-mail: mibs@cablelabs.com")
if mibBuilder.loadTexts:
    docsLoadBalanceMib.setDescription("This is the MIB Module for the load balancing. Load balancing is manageable on a per-CM basis. Each CM is assigned: a) to a set of channels (a Load Balancing Group) among which it can be moved by the CMTS b) a policy which governs if and when the CM can be moved c) a priority value which can be used by the CMTS in order to select CMs to move.")


# Types definitions


# TEXTUAL-CONVENTIONS



class ChannelChgInitTechMap(TextualConvention, Bits):
    status = "current"
    namedValues = NamedValues(
        *(("reinitializeMac", 0),
          ("broadcastInitRanging", 1),
          ("unicastInitRanging", 2),
          ("initRanging", 3),
          ("direct", 4))
    )
    if mibBuilder.loadTexts:
        description = "This textual convention enumerates the Initialization techniques for Dynamic Channel Change (DCC). The techniques are represented by the 5 most significant bits (MSB). Bits 0 through 4 map to initialization techniques 0 through 4. Each bit position represents the internal associated technique as described below: reinitializeMac(0) : Reinitialize the MAC broadcastInitRanging(1): Perform Broadcast initial ranging on new channel before normal operation unicastInitRanging(2) : Perform unicast ranging on new channel before normal operation initRanging(3) : Perform either broadcast or unicast ranging on new channel before normal operation direct(4) : Use the new channel(s) directly without re-initializing or ranging Multiple bits selection in 1's means the CMTS selects the best suitable technique among the selected in a proprietary manner. An empty value or a value with all bits in '0' means no channel changes allowed"


# MIB Managed Objects in the order of their OIDs

_DocsLoadBalNotifications_ObjectIdentity = ObjectIdentity
docsLoadBalNotifications = _DocsLoadBalNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 0)
)
_DocsLoadBalMibObjects_ObjectIdentity = ObjectIdentity
docsLoadBalMibObjects = _DocsLoadBalMibObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1)
)
_DocsLoadBalSystem_ObjectIdentity = ObjectIdentity
docsLoadBalSystem = _DocsLoadBalSystem_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 1)
)
_DocsLoadBalEnable_Type = TruthValue
_DocsLoadBalEnable_Object = MibScalar
docsLoadBalEnable = _DocsLoadBalEnable_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 1, 1),
    _DocsLoadBalEnable_Type()
)
docsLoadBalEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsLoadBalEnable.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalEnable.setDescription("Setting this object to true(1) enables internal autonomous load balancing operation on this CMTS. Setting it to false(2) disables the autonomous load balancing operations. However moving a cable modem via docsLoadBalChgOverTable is allowed even when this object is set to false(2).")
_DocsLoadBalCmtsCmStatusTable_Object = MibTable
docsLoadBalCmtsCmStatusTable = _DocsLoadBalCmtsCmStatusTable_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 1, 4)
)
if mibBuilder.loadTexts:
    docsLoadBalCmtsCmStatusTable.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalCmtsCmStatusTable.setDescription("The list contains the load balancing attributes associated with the cable modem. ")
_DocsLoadBalCmtsCmStatusEntry_Object = MibTableRow
docsLoadBalCmtsCmStatusEntry = _DocsLoadBalCmtsCmStatusEntry_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 1, 4, 1)
)
if mibBuilder.loadTexts:
    docsLoadBalCmtsCmStatusEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalCmtsCmStatusEntry.setDescription("Additional objects for docsIfCmtsCmStatusTable entry that relate to load balancing ")
_DocsLoadBalCmtsCmStatusGroupId_Type = Unsigned32
_DocsLoadBalCmtsCmStatusGroupId_Object = MibTableColumn
docsLoadBalCmtsCmStatusGroupId = _DocsLoadBalCmtsCmStatusGroupId_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 1, 4, 1, 1),
    _DocsLoadBalCmtsCmStatusGroupId_Type()
)
docsLoadBalCmtsCmStatusGroupId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsLoadBalCmtsCmStatusGroupId.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalCmtsCmStatusGroupId.setDescription("The Group ID associated with this cable modem.")
_DocsLoadBalCmtsCmStatusPolicyId_Type = Unsigned32
_DocsLoadBalCmtsCmStatusPolicyId_Object = MibTableColumn
docsLoadBalCmtsCmStatusPolicyId = _DocsLoadBalCmtsCmStatusPolicyId_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 1, 4, 1, 2),
    _DocsLoadBalCmtsCmStatusPolicyId_Type()
)
docsLoadBalCmtsCmStatusPolicyId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsLoadBalCmtsCmStatusPolicyId.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalCmtsCmStatusPolicyId.setDescription("The Policy ID associated with this cable modem.")
_DocsLoadBalCmtsCmStatusPriority_Type = Unsigned32
_DocsLoadBalCmtsCmStatusPriority_Object = MibTableColumn
docsLoadBalCmtsCmStatusPriority = _DocsLoadBalCmtsCmStatusPriority_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 1, 4, 1, 3),
    _DocsLoadBalCmtsCmStatusPriority_Type()
)
docsLoadBalCmtsCmStatusPriority.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsLoadBalCmtsCmStatusPriority.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalCmtsCmStatusPriority.setDescription("The Priority associated with this cable modem.")
_DocsLoadBalChgOverObjects_ObjectIdentity = ObjectIdentity
docsLoadBalChgOverObjects = _DocsLoadBalChgOverObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 2)
)
_DocsLoadBalChgOverGroup_ObjectIdentity = ObjectIdentity
docsLoadBalChgOverGroup = _DocsLoadBalChgOverGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 2, 1)
)


class _DocsLoadBalChgOverMacAddress_Type(MacAddress):
    """Custom type docsLoadBalChgOverMacAddress based on MacAddress"""
    defaultHexValue = "000000000000"


_DocsLoadBalChgOverMacAddress_Type.__name__ = "MacAddress"
_DocsLoadBalChgOverMacAddress_Object = MibScalar
docsLoadBalChgOverMacAddress = _DocsLoadBalChgOverMacAddress_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 2, 1, 1),
    _DocsLoadBalChgOverMacAddress_Type()
)
docsLoadBalChgOverMacAddress.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsLoadBalChgOverMacAddress.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalChgOverMacAddress.setDescription("The mac address of the cable modem that the CMTS instructs to move to a new downstream frequency and/or upstream channel.")


class _DocsLoadBalChgOverDownFrequency_Type(Integer32):
    """Custom type docsLoadBalChgOverDownFrequency based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1000000000),
    )


_DocsLoadBalChgOverDownFrequency_Type.__name__ = "Integer32"
_DocsLoadBalChgOverDownFrequency_Object = MibScalar
docsLoadBalChgOverDownFrequency = _DocsLoadBalChgOverDownFrequency_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 2, 1, 2),
    _DocsLoadBalChgOverDownFrequency_Type()
)
docsLoadBalChgOverDownFrequency.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsLoadBalChgOverDownFrequency.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalChgOverDownFrequency.setUnits("hertz")
if mibBuilder.loadTexts:
    docsLoadBalChgOverDownFrequency.setDescription("The new downstream frequency to which the cable modem is instructed to move. The value 0 indicates that the CMTS does not create a TLV for the downstream frequency in the DCC-REQ message. This object has no meaning when executing UCC operations.")


class _DocsLoadBalChgOverUpChannelId_Type(Integer32):
    """Custom type docsLoadBalChgOverUpChannelId based on Integer32"""
    defaultValue = -1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 255),
    )


_DocsLoadBalChgOverUpChannelId_Type.__name__ = "Integer32"
_DocsLoadBalChgOverUpChannelId_Object = MibScalar
docsLoadBalChgOverUpChannelId = _DocsLoadBalChgOverUpChannelId_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 2, 1, 3),
    _DocsLoadBalChgOverUpChannelId_Type()
)
docsLoadBalChgOverUpChannelId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsLoadBalChgOverUpChannelId.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalChgOverUpChannelId.setDescription("The new upstream channel ID to which the cable modem is instructed to move. The value -1 indicates that the CMTS does not create a TLV for the upstream channel ID in the channel change request.")
_DocsLoadBalChgOverInitTech_Type = ChannelChgInitTechMap
_DocsLoadBalChgOverInitTech_Object = MibScalar
docsLoadBalChgOverInitTech = _DocsLoadBalChgOverInitTech_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 2, 1, 4),
    _DocsLoadBalChgOverInitTech_Type()
)
docsLoadBalChgOverInitTech.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsLoadBalChgOverInitTech.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalChgOverInitTech.setDescription("The initialization technique that the cable modem is instructed to use when performing change over operation. By default this object is initialized with all the defined bits having a value of '1'.")


class _DocsLoadBalChgOverCmd_Type(Integer32):
    """Custom type docsLoadBalChgOverCmd based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("any", 1),
          ("dcc", 2),
          ("ucc", 3))
    )


_DocsLoadBalChgOverCmd_Type.__name__ = "Integer32"
_DocsLoadBalChgOverCmd_Object = MibScalar
docsLoadBalChgOverCmd = _DocsLoadBalChgOverCmd_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 2, 1, 5),
    _DocsLoadBalChgOverCmd_Type()
)
docsLoadBalChgOverCmd.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsLoadBalChgOverCmd.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalChgOverCmd.setDescription("The change over command that the CMTS is instructed use when performing change over operation. The any(1) value indicates that the CMTS is to use its own algorithm to determine the appropriate command.")


class _DocsLoadBalChgOverCommit_Type(TruthValue):
    """Custom type docsLoadBalChgOverCommit based on TruthValue"""
    defaultValue = 2


_DocsLoadBalChgOverCommit_Type.__name__ = "TruthValue"
_DocsLoadBalChgOverCommit_Object = MibScalar
docsLoadBalChgOverCommit = _DocsLoadBalChgOverCommit_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 2, 1, 6),
    _DocsLoadBalChgOverCommit_Type()
)
docsLoadBalChgOverCommit.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsLoadBalChgOverCommit.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalChgOverCommit.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I04-030730, Sections C.4.1, 11.4.5.1.")
if mibBuilder.loadTexts:
    docsLoadBalChgOverCommit.setDescription("The command to execute the DCC/UCC operation when set to true(1). The following are reasons for rejecting an SNMP SET to this object: - The MAC address in docsLoadBalChgOverMacAddr is not an existing MAC address in docsIfCmtsMacToCmEntry. - docsLoadBalChgOverCmd is ucc(3) and docsLoadBalChgOverUpChannelId is '-1', - docsLoadBalChgOverUpChannelId is '-1' and docsLoadBalChgOverDownFrequency is '0'. - DCC/UCC operation is currently being executed for the cable modem, on which the new command is committed, specifically if the value of docsLoadBalChgOverStatusValue is one of: messageSent(1), modemDeparting(4), waitToSendMessage(6). - An UCC operation is committed for a non-existing upstream channel ID or the corresponding ifOperStatus is down(2). - A DCC operation is committed for an invalid or non-existing downstream frequency, or the corresponding ifOperStatus is down(2). In those cases, the SET is rejected with an error code 'commitFailed'. After processing the SNMP SET the information in docsLoadBalChgOverGroup is updated in a corresponding entry in docsLoadBalChgOverStatusEntry. Reading this object always returns false(2).")
_DocsLoadBalChgOverLastCommit_Type = TimeStamp
_DocsLoadBalChgOverLastCommit_Object = MibScalar
docsLoadBalChgOverLastCommit = _DocsLoadBalChgOverLastCommit_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 2, 1, 7),
    _DocsLoadBalChgOverLastCommit_Type()
)
docsLoadBalChgOverLastCommit.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsLoadBalChgOverLastCommit.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalChgOverLastCommit.setDescription("The value of sysUpTime when docsLoadBalChgOverCommit was last set to true. Zero if never set.")
_DocsLoadBalChgOverStatusTable_Object = MibTable
docsLoadBalChgOverStatusTable = _DocsLoadBalChgOverStatusTable_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 2, 2)
)
if mibBuilder.loadTexts:
    docsLoadBalChgOverStatusTable.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalChgOverStatusTable.setDescription("A table of CMTS operation entries to reports the status of cable modems instructed to move to a new downstream and/or upstream channel. Using the docsLoadBalChgOverGroup objects. An entry in this table is created or updated for the entry with docsIfCmtsCmStatusIndex that correspond to the cable modem MAC address of the Load Balancing operation. docsLoadBalChgOverCommit to true(1).")
_DocsLoadBalChgOverStatusEntry_Object = MibTableRow
docsLoadBalChgOverStatusEntry = _DocsLoadBalChgOverStatusEntry_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 2, 2, 1)
)
docsLoadBalChgOverStatusEntry.setIndexNames(
    (0, "DOCS-IF-MIB", "docsIfCmtsCmStatusIndex"),
)
if mibBuilder.loadTexts:
    docsLoadBalChgOverStatusEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalChgOverStatusEntry.setDescription("A CMTS operation entry to instruct a cable modem to move to a new downstream frequency and/or upstream channel. An operator can use this to initiate an operation in CMTS to instruct the selected cable modem to move to a new downstream frequency and/or upstream channel.")
_DocsLoadBalChgOverStatusMacAddr_Type = MacAddress
_DocsLoadBalChgOverStatusMacAddr_Object = MibTableColumn
docsLoadBalChgOverStatusMacAddr = _DocsLoadBalChgOverStatusMacAddr_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 2, 2, 1, 1),
    _DocsLoadBalChgOverStatusMacAddr_Type()
)
docsLoadBalChgOverStatusMacAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsLoadBalChgOverStatusMacAddr.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalChgOverStatusMacAddr.setDescription("The mac address set in docsLoadBalChgOverMacAddress.")


class _DocsLoadBalChgOverStatusDownFreq_Type(Integer32):
    """Custom type docsLoadBalChgOverStatusDownFreq based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1000000000),
    )


_DocsLoadBalChgOverStatusDownFreq_Type.__name__ = "Integer32"
_DocsLoadBalChgOverStatusDownFreq_Object = MibTableColumn
docsLoadBalChgOverStatusDownFreq = _DocsLoadBalChgOverStatusDownFreq_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 2, 2, 1, 2),
    _DocsLoadBalChgOverStatusDownFreq_Type()
)
docsLoadBalChgOverStatusDownFreq.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsLoadBalChgOverStatusDownFreq.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalChgOverStatusDownFreq.setUnits("hertz")
if mibBuilder.loadTexts:
    docsLoadBalChgOverStatusDownFreq.setDescription("The Downstream frequency set in docsLoadBalChgOverDownFrequency.")


class _DocsLoadBalChgOverStatusUpChnId_Type(Integer32):
    """Custom type docsLoadBalChgOverStatusUpChnId based on Integer32"""
    defaultValue = -1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 255),
    )


_DocsLoadBalChgOverStatusUpChnId_Type.__name__ = "Integer32"
_DocsLoadBalChgOverStatusUpChnId_Object = MibTableColumn
docsLoadBalChgOverStatusUpChnId = _DocsLoadBalChgOverStatusUpChnId_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 2, 2, 1, 3),
    _DocsLoadBalChgOverStatusUpChnId_Type()
)
docsLoadBalChgOverStatusUpChnId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsLoadBalChgOverStatusUpChnId.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalChgOverStatusUpChnId.setDescription("The upstream channel ID set in docsLoadBalChgOverUpChannelId.")
_DocsLoadBalChgOverStatusInitTech_Type = ChannelChgInitTechMap
_DocsLoadBalChgOverStatusInitTech_Object = MibTableColumn
docsLoadBalChgOverStatusInitTech = _DocsLoadBalChgOverStatusInitTech_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 2, 2, 1, 4),
    _DocsLoadBalChgOverStatusInitTech_Type()
)
docsLoadBalChgOverStatusInitTech.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsLoadBalChgOverStatusInitTech.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalChgOverStatusInitTech.setDescription("The initialization technique set in docsLoadBalChgOverInitTech.")


class _DocsLoadBalChgOverStatusCmd_Type(Integer32):
    """Custom type docsLoadBalChgOverStatusCmd based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("any", 1),
          ("dcc", 2),
          ("ucc", 3))
    )


_DocsLoadBalChgOverStatusCmd_Type.__name__ = "Integer32"
_DocsLoadBalChgOverStatusCmd_Object = MibTableColumn
docsLoadBalChgOverStatusCmd = _DocsLoadBalChgOverStatusCmd_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 2, 2, 1, 5),
    _DocsLoadBalChgOverStatusCmd_Type()
)
docsLoadBalChgOverStatusCmd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsLoadBalChgOverStatusCmd.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalChgOverStatusCmd.setDescription("The load balancing command set in docsLoadBalChgOverCmd.")


class _DocsLoadBalChgOverStatusValue_Type(Integer32):
    """Custom type docsLoadBalChgOverStatusValue based on Integer32"""
    defaultValue = 4

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9,
              10)
        )
    )
    namedValues = NamedValues(
        *(("messageSent", 1),
          ("noOpNeeded", 2),
          ("modemDeparting", 3),
          ("waitToSendMessage", 4),
          ("cmOperationRejected", 5),
          ("cmtsOperationRejected", 6),
          ("timeOutT13", 7),
          ("timeOutT15", 8),
          ("rejectinit", 9),
          ("success", 10))
    )


_DocsLoadBalChgOverStatusValue_Type.__name__ = "Integer32"
_DocsLoadBalChgOverStatusValue_Object = MibTableColumn
docsLoadBalChgOverStatusValue = _DocsLoadBalChgOverStatusValue_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 2, 2, 1, 6),
    _DocsLoadBalChgOverStatusValue_Type()
)
docsLoadBalChgOverStatusValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsLoadBalChgOverStatusValue.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalChgOverStatusValue.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I04-030730, Sections C.4.1, 11.4.5.1.")
if mibBuilder.loadTexts:
    docsLoadBalChgOverStatusValue.setDescription("The status of the specified DCC/UCC operation. The enumerations are: messageSent(1): The CMTS has sent change over request message to the cable modem. noOpNeed(2): A operation was requested in which neither the DS Frequency nor the Upstream Channel ID was changed. An active value in this entry's row status indicates that no CMTS operation is required. modemDeparting(3): The cable modem has responded with a change over response of either a DCC-RSP with a confirmation code of depart(180) or a UCC-RSP. waitToSendMessage(4): The specified operation is active and CMTS is waiting to send the channel change message with channel info to the cable modem. cmOperationRejected(5): Channel Change (such as DCC or UCC) operation was rejected by the cable modem. cmtsOperationRejected(6) Channel Change (such as DCC or UCC) operation was rejected by the Cable modem Termination System. timeOutT13(7): Failure due to no DCC-RSP with confirmation code depart(180) received prior to expiration of the T13 timer. timeOutT15(8): T15 timer timed out prior to the arrival of a bandwidth request, RNG-REQ message, or DCC-RSP message with confirmation code of arrive(181) from the cable modem. rejectInit(9): DCC operation rejected due to unsupported initialization tech requested. success(10): CMTS received an indication that the CM successfully completed the change over operation. e.g., If an initialization technique of re-initialize the MAC is used, success in indicated by the receipt of a DCC-RSP message with a confirmation code of depart(180). In all other cases, success is indicated by: (1) the CMTS received a DCC-RSP message with confirmation code of arrive(181) or (2) the CMTS internally confirms the presence of the CM on the new channel.")
_DocsLoadBalChgOverStatusUpdate_Type = TimeStamp
_DocsLoadBalChgOverStatusUpdate_Object = MibTableColumn
docsLoadBalChgOverStatusUpdate = _DocsLoadBalChgOverStatusUpdate_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 2, 2, 1, 7),
    _DocsLoadBalChgOverStatusUpdate_Type()
)
docsLoadBalChgOverStatusUpdate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsLoadBalChgOverStatusUpdate.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalChgOverStatusUpdate.setDescription("The value of sysUpTime when docsLoadBalChgOverStatusValue was last updated.")
_DocsLoadBalGrpObjects_ObjectIdentity = ObjectIdentity
docsLoadBalGrpObjects = _DocsLoadBalGrpObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 3)
)
_DocsLoadBalGrpTable_Object = MibTable
docsLoadBalGrpTable = _DocsLoadBalGrpTable_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 3, 1)
)
if mibBuilder.loadTexts:
    docsLoadBalGrpTable.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalGrpTable.setDescription("This table contains the attributes of the load balancing groups present in this CMTS.")
_DocsLoadBalGrpEntry_Object = MibTableRow
docsLoadBalGrpEntry = _DocsLoadBalGrpEntry_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 3, 1, 1)
)
docsLoadBalGrpEntry.setIndexNames(
    (0, "DOCS-LOADBALANCING-MIB", "docsLoadBalGrpId"),
)
if mibBuilder.loadTexts:
    docsLoadBalGrpEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalGrpEntry.setDescription("A set of attributes of load balancing group in the CMTS. It is index by a docsLoadBalGrpId which is unique within a CMTS. Entries in this table persist after CMTS initialization.")


class _DocsLoadBalGrpId_Type(Unsigned32):
    """Custom type docsLoadBalGrpId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_DocsLoadBalGrpId_Type.__name__ = "Unsigned32"
_DocsLoadBalGrpId_Object = MibTableColumn
docsLoadBalGrpId = _DocsLoadBalGrpId_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 3, 1, 1, 1),
    _DocsLoadBalGrpId_Type()
)
docsLoadBalGrpId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsLoadBalGrpId.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalGrpId.setDescription("A unique index assigned to the load balancing group by the CMTS.")


class _DocsLoadBalGrpIsRestricted_Type(TruthValue):
    """Custom type docsLoadBalGrpIsRestricted based on TruthValue"""
    defaultValue = 2


_DocsLoadBalGrpIsRestricted_Type.__name__ = "TruthValue"
_DocsLoadBalGrpIsRestricted_Object = MibTableColumn
docsLoadBalGrpIsRestricted = _DocsLoadBalGrpIsRestricted_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 3, 1, 1, 2),
    _DocsLoadBalGrpIsRestricted_Type()
)
docsLoadBalGrpIsRestricted.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsLoadBalGrpIsRestricted.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalGrpIsRestricted.setDescription("A value true(1)Indicates type of load balancing group. A Restricted Load Balancing Group is associated to a specific provisioned set of cable modems. Restricted Load Balancing Group is used to accommodate a topology specific or provisioning specific restriction. Example such as a group that are reserved for business customers). Setting this object to true(1) means it is a Restricted Load Balancing type and setting it to false(2) means it is a General Load Balancing group type. This object should not be changed while its group ID is referenced by an active entry in docsLoadBalRestrictCmEntry.")
_DocsLoadBalGrpInitTech_Type = ChannelChgInitTechMap
_DocsLoadBalGrpInitTech_Object = MibTableColumn
docsLoadBalGrpInitTech = _DocsLoadBalGrpInitTech_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 3, 1, 1, 3),
    _DocsLoadBalGrpInitTech_Type()
)
docsLoadBalGrpInitTech.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsLoadBalGrpInitTech.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalGrpInitTech.setDescription("The initialization techniques that the CMTS can use when load balancing cable modems in the load balancing group. By default this object is initialized with all the defined bits having a value of '1'.")


class _DocsLoadBalGrpDefaultPolicy_Type(Unsigned32):
    """Custom type docsLoadBalGrpDefaultPolicy based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_DocsLoadBalGrpDefaultPolicy_Type.__name__ = "Unsigned32"
_DocsLoadBalGrpDefaultPolicy_Object = MibTableColumn
docsLoadBalGrpDefaultPolicy = _DocsLoadBalGrpDefaultPolicy_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 3, 1, 1, 4),
    _DocsLoadBalGrpDefaultPolicy_Type()
)
docsLoadBalGrpDefaultPolicy.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsLoadBalGrpDefaultPolicy.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalGrpDefaultPolicy.setDescription("Each Load Balancing Group has a default Load Balancing Policy. A policy is described by a set of conditions (rules) that govern the load balancing process for a cable modem. The CMTS assigns this Policy ID value to a cable modem associated with the group ID when the cable modem does not signal a Policy ID during registration. The Policy ID value is intended to be a numeric reference to a row entry in docsLoadBalPolicyEntry. However, It is not required to have an existing or active entry in docsLoadBalPolicyEntry when setting the value of docsLoadBalGrpDefaultPolicy, in which case it indicates no policy is associated with the load Balancing Group. The Policy ID of value 0 is reserved to indicate no policy is associated with the load balancing group.")


class _DocsLoadBalGrpEnable_Type(TruthValue):
    """Custom type docsLoadBalGrpEnable based on TruthValue"""
    defaultValue = 1


_DocsLoadBalGrpEnable_Type.__name__ = "TruthValue"
_DocsLoadBalGrpEnable_Object = MibTableColumn
docsLoadBalGrpEnable = _DocsLoadBalGrpEnable_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 3, 1, 1, 5),
    _DocsLoadBalGrpEnable_Type()
)
docsLoadBalGrpEnable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsLoadBalGrpEnable.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalGrpEnable.setDescription("Setting this object to true(1) enables internal autonomous load balancing on this group. Setting it to false(2) disables the load balancing operation on this group.")
_DocsLoadBalGrpChgOverSuccess_Type = Counter32
_DocsLoadBalGrpChgOverSuccess_Object = MibTableColumn
docsLoadBalGrpChgOverSuccess = _DocsLoadBalGrpChgOverSuccess_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 3, 1, 1, 6),
    _DocsLoadBalGrpChgOverSuccess_Type()
)
docsLoadBalGrpChgOverSuccess.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsLoadBalGrpChgOverSuccess.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalGrpChgOverSuccess.setDescription("The number of successful load balancing change over operations initiated within this load balancing group.")
_DocsLoadBalGrpChgOverFails_Type = Counter32
_DocsLoadBalGrpChgOverFails_Object = MibTableColumn
docsLoadBalGrpChgOverFails = _DocsLoadBalGrpChgOverFails_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 3, 1, 1, 7),
    _DocsLoadBalGrpChgOverFails_Type()
)
docsLoadBalGrpChgOverFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsLoadBalGrpChgOverFails.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalGrpChgOverFails.setDescription("The number of failed load balancing change over operations initiated within this load balancing group.")
_DocsLoadBalGrpStatus_Type = RowStatus
_DocsLoadBalGrpStatus_Object = MibTableColumn
docsLoadBalGrpStatus = _DocsLoadBalGrpStatus_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 3, 1, 1, 8),
    _DocsLoadBalGrpStatus_Type()
)
docsLoadBalGrpStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsLoadBalGrpStatus.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalGrpStatus.setDescription("Indicates the status of the row in this table. Setting this object to 'destroy' or 'notInService' for a group ID entry already referenced by docsLoadBalChannelEntry, docsLoadBalChnPairsEntry or docsLoadBalRestrictCmEntry returns an error code inconsistentValue.")
_DocsLoadBalChannelTable_Object = MibTable
docsLoadBalChannelTable = _DocsLoadBalChannelTable_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 3, 2)
)
if mibBuilder.loadTexts:
    docsLoadBalChannelTable.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalChannelTable.setDescription("Lists all upstream and downstream channels associated with load balancing groups.")
_DocsLoadBalChannelEntry_Object = MibTableRow
docsLoadBalChannelEntry = _DocsLoadBalChannelEntry_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 3, 2, 1)
)
docsLoadBalChannelEntry.setIndexNames(
    (0, "DOCS-LOADBALANCING-MIB", "docsLoadBalGrpId"),
    (0, "DOCS-LOADBALANCING-MIB", "docsLoadBalChannelIfIndex"),
)
if mibBuilder.loadTexts:
    docsLoadBalChannelEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalChannelEntry.setDescription("Lists a specific upstream or downstream, within a load Balancing group. An entry in this table exists for each ifEntry with an ifType of docsCableDownstream(128) and docsCableUpstream(129) associated with the Load Balancing Group. Entries in this table persist after CMTS initialization.")
_DocsLoadBalChannelIfIndex_Type = InterfaceIndex
_DocsLoadBalChannelIfIndex_Object = MibTableColumn
docsLoadBalChannelIfIndex = _DocsLoadBalChannelIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 3, 2, 1, 1),
    _DocsLoadBalChannelIfIndex_Type()
)
docsLoadBalChannelIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsLoadBalChannelIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalChannelIfIndex.setDescription("The ifIndex of either the downstream or upstream.")
_DocsLoadBalChannelStatus_Type = RowStatus
_DocsLoadBalChannelStatus_Object = MibTableColumn
docsLoadBalChannelStatus = _DocsLoadBalChannelStatus_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 3, 2, 1, 2),
    _DocsLoadBalChannelStatus_Type()
)
docsLoadBalChannelStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsLoadBalChannelStatus.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalChannelStatus.setDescription("Indicates the status of the rows in this table. Creating entries in this table requires an existing value for docsLoadBalGrpId in docsLoadBalGrpEntry and an existing value of docsLoadBalChannelIfIndex in ifEntry, otherwise is rejected with error 'noCreation'. Setting this object to 'destroy' or 'notInService for a a row entry that is being referenced by docsLoadBalChnPairsEntry is rejected with error code inconsistentValue.")
_DocsLoadBalChnPairsTable_Object = MibTable
docsLoadBalChnPairsTable = _DocsLoadBalChnPairsTable_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 3, 3)
)
if mibBuilder.loadTexts:
    docsLoadBalChnPairsTable.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalChnPairsTable.setDescription("This table contains pairs of upstream channels within a Load Balancing Group. Entries in this table are used to override the initialization techniques defined for the associated Load Balancing Group.")
_DocsLoadBalChnPairsEntry_Object = MibTableRow
docsLoadBalChnPairsEntry = _DocsLoadBalChnPairsEntry_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 3, 3, 1)
)
docsLoadBalChnPairsEntry.setIndexNames(
    (0, "DOCS-LOADBALANCING-MIB", "docsLoadBalGrpId"),
    (0, "DOCS-LOADBALANCING-MIB", "docsLoadBalChnPairsIfIndexDepart"),
    (0, "DOCS-LOADBALANCING-MIB", "docsLoadBalChnPairsIfIndexArrive"),
)
if mibBuilder.loadTexts:
    docsLoadBalChnPairsEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalChnPairsEntry.setDescription("An entry in this table describes a channel pair for which an initialization technique override is needed. On a CMTS which supports logical upstream channels (ifType is equal to docsCableUpstreamChannel(205)), the entries in this table correspond to pairs of ifType 205. On a CMTS which only supports physical upstream channels (ifType is equal to docsCableUpstream(129)), the entries in this table correspond to pairs of ifType 129. Entries in this table persist after CMTS initialization.")
_DocsLoadBalChnPairsIfIndexDepart_Type = InterfaceIndex
_DocsLoadBalChnPairsIfIndexDepart_Object = MibTableColumn
docsLoadBalChnPairsIfIndexDepart = _DocsLoadBalChnPairsIfIndexDepart_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 3, 3, 1, 1),
    _DocsLoadBalChnPairsIfIndexDepart_Type()
)
docsLoadBalChnPairsIfIndexDepart.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsLoadBalChnPairsIfIndexDepart.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalChnPairsIfIndexDepart.setDescription("This index indicates the ifIndex of the upstream channel from which a cable modem would depart in a load balancing channel change operation.")
_DocsLoadBalChnPairsIfIndexArrive_Type = InterfaceIndex
_DocsLoadBalChnPairsIfIndexArrive_Object = MibTableColumn
docsLoadBalChnPairsIfIndexArrive = _DocsLoadBalChnPairsIfIndexArrive_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 3, 3, 1, 2),
    _DocsLoadBalChnPairsIfIndexArrive_Type()
)
docsLoadBalChnPairsIfIndexArrive.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsLoadBalChnPairsIfIndexArrive.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalChnPairsIfIndexArrive.setDescription("This index indicates the ifIndex of the upstream channel on which a cable modem would arrive in a load balancing channel change operation.")


class _DocsLoadBalChnPairsOperStatus_Type(Integer32):
    """Custom type docsLoadBalChnPairsOperStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("operational", 1),
          ("notOperational", 2))
    )


_DocsLoadBalChnPairsOperStatus_Type.__name__ = "Integer32"
_DocsLoadBalChnPairsOperStatus_Object = MibTableColumn
docsLoadBalChnPairsOperStatus = _DocsLoadBalChnPairsOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 3, 3, 1, 3),
    _DocsLoadBalChnPairsOperStatus_Type()
)
docsLoadBalChnPairsOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsLoadBalChnPairsOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalChnPairsOperStatus.setDescription("Operational status of the channel pair. The value operational(1) indicates that ifOperStatus of both channels is up(1). The value notOperational(2) means that ifOperStatus of one or both is not up(1).")
_DocsLoadBalChnPairsInitTech_Type = ChannelChgInitTechMap
_DocsLoadBalChnPairsInitTech_Object = MibTableColumn
docsLoadBalChnPairsInitTech = _DocsLoadBalChnPairsInitTech_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 3, 3, 1, 4),
    _DocsLoadBalChnPairsInitTech_Type()
)
docsLoadBalChnPairsInitTech.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsLoadBalChnPairsInitTech.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalChnPairsInitTech.setDescription("Specifies initialization technique for load balancing for the Depart/Arrive pair. By default this object's value is the initialization technique configured for the Load Balancing Group indicated by docsLoadBalGrpId.")
_DocsLoadBalChnPairsRowStatus_Type = RowStatus
_DocsLoadBalChnPairsRowStatus_Object = MibTableColumn
docsLoadBalChnPairsRowStatus = _DocsLoadBalChnPairsRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 3, 3, 1, 5),
    _DocsLoadBalChnPairsRowStatus_Type()
)
docsLoadBalChnPairsRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsLoadBalChnPairsRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalChnPairsRowStatus.setDescription("The object for conceptual rows creation. An attempt to create a row with values for docsLoadBalChnPairsIfIndexDepart or docsLoadBalChnPairsIfIndexArrive which are not a part of the Load Balancing Group (or for a 2.0 CMTS are not logical channels (ifType 205)) are rejected with a 'noCreation' error status reported. There is no restriction on settings columns in this table when the value of docsLoadBalChnPairsRowStatus is active(1).")
_DocsLoadBalRestrictCmTable_Object = MibTable
docsLoadBalRestrictCmTable = _DocsLoadBalRestrictCmTable_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 3, 4)
)
if mibBuilder.loadTexts:
    docsLoadBalRestrictCmTable.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalRestrictCmTable.setDescription("Lists all cable modems in each Restricted Load Balancing Groups.")
_DocsLoadBalRestrictCmEntry_Object = MibTableRow
docsLoadBalRestrictCmEntry = _DocsLoadBalRestrictCmEntry_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 3, 4, 1)
)
docsLoadBalRestrictCmEntry.setIndexNames(
    (0, "DOCS-LOADBALANCING-MIB", "docsLoadBalGrpId"),
    (0, "DOCS-LOADBALANCING-MIB", "docsLoadBalRestrictCmIndex"),
)
if mibBuilder.loadTexts:
    docsLoadBalRestrictCmEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalRestrictCmEntry.setDescription("An entry of modem within a restricted load balancing group type. An entry represents a cable modem that is associated with the Restricted Load Balancing Group ID of a Restricted Load Balancing Group. Entries in this table persist after CMTS initialization.")


class _DocsLoadBalRestrictCmIndex_Type(Unsigned32):
    """Custom type docsLoadBalRestrictCmIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_DocsLoadBalRestrictCmIndex_Type.__name__ = "Unsigned32"
_DocsLoadBalRestrictCmIndex_Object = MibTableColumn
docsLoadBalRestrictCmIndex = _DocsLoadBalRestrictCmIndex_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 3, 4, 1, 1),
    _DocsLoadBalRestrictCmIndex_Type()
)
docsLoadBalRestrictCmIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsLoadBalRestrictCmIndex.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalRestrictCmIndex.setDescription("The index that uniquely identifies an entry which represents restricted cable modem(s) within each Restricted Load Balancing Group.")
_DocsLoadBalRestrictCmMACAddr_Type = MacAddress
_DocsLoadBalRestrictCmMACAddr_Object = MibTableColumn
docsLoadBalRestrictCmMACAddr = _DocsLoadBalRestrictCmMACAddr_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 3, 4, 1, 2),
    _DocsLoadBalRestrictCmMACAddr_Type()
)
docsLoadBalRestrictCmMACAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsLoadBalRestrictCmMACAddr.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalRestrictCmMACAddr.setDescription("Mac Address of the cable modem within the restricted load balancing group.")


class _DocsLoadBalRestrictCmMacAddrMask_Type(OctetString):
    """Custom type docsLoadBalRestrictCmMacAddrMask based on OctetString"""
    defaultHexValue = ""

    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 0),
        ValueSizeConstraint(6, 6),
    )


_DocsLoadBalRestrictCmMacAddrMask_Type.__name__ = "OctetString"
_DocsLoadBalRestrictCmMacAddrMask_Object = MibTableColumn
docsLoadBalRestrictCmMacAddrMask = _DocsLoadBalRestrictCmMacAddrMask_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 3, 4, 1, 3),
    _DocsLoadBalRestrictCmMacAddrMask_Type()
)
docsLoadBalRestrictCmMacAddrMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsLoadBalRestrictCmMacAddrMask.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalRestrictCmMacAddrMask.setDescription("A bit mask acting as a wild card to associate a set of modem MAC addresses to the same Group ID. Cable modem look up is performed first with entries containing this value not null, if several entries match, the largest consecutive bit match from MSB to LSB is used. Empty value is equivalent to the bit mask all in ones.")
_DocsLoadBalRestrictCmStatus_Type = RowStatus
_DocsLoadBalRestrictCmStatus_Object = MibTableColumn
docsLoadBalRestrictCmStatus = _DocsLoadBalRestrictCmStatus_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 3, 4, 1, 4),
    _DocsLoadBalRestrictCmStatus_Type()
)
docsLoadBalRestrictCmStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsLoadBalRestrictCmStatus.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalRestrictCmStatus.setDescription("Indicates the status of the rows in this table. The attempt to create an entry associated to a group ID with docsLoadBalGrpIsRestricted equal to false(2) returns an error 'noCreation'. There is no restriction on settings columns in this table any time.")
_DocsLoadBalPolicyObjects_ObjectIdentity = ObjectIdentity
docsLoadBalPolicyObjects = _DocsLoadBalPolicyObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 4)
)
_DocsLoadBalPolicyTable_Object = MibTable
docsLoadBalPolicyTable = _DocsLoadBalPolicyTable_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 4, 1)
)
if mibBuilder.loadTexts:
    docsLoadBalPolicyTable.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalPolicyTable.setDescription("This table describes the set of Load Balancing policies. Rows in this table might be referenced by rows in docsLoadBalGrpEntry.")
_DocsLoadBalPolicyEntry_Object = MibTableRow
docsLoadBalPolicyEntry = _DocsLoadBalPolicyEntry_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 4, 1, 1)
)
docsLoadBalPolicyEntry.setIndexNames(
    (0, "DOCS-LOADBALANCING-MIB", "docsLoadBalPolicyId"),
    (0, "DOCS-LOADBALANCING-MIB", "docsLoadBalPolicyRuleId"),
)
if mibBuilder.loadTexts:
    docsLoadBalPolicyEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalPolicyEntry.setDescription("Entries containing rules for policies. When a load balancing policy is defined by multiple rules, all the rules apply. Load balancing rules can be created to allow for specific vendor-defined load balancing actions. However there is a basic rule that the CMTS is required to support by configuring a pointer in docsLoadBalPolicyRulePtr to the table docsLoadBalBasicRuleTable. Vendor specific rules may be added by pointing the object docsLoadBalPolicyRulePtr to proprietary mib structures. Entries in this table persist after CMTS initialization.")


class _DocsLoadBalPolicyId_Type(Unsigned32):
    """Custom type docsLoadBalPolicyId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_DocsLoadBalPolicyId_Type.__name__ = "Unsigned32"
_DocsLoadBalPolicyId_Object = MibTableColumn
docsLoadBalPolicyId = _DocsLoadBalPolicyId_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 4, 1, 1, 1),
    _DocsLoadBalPolicyId_Type()
)
docsLoadBalPolicyId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsLoadBalPolicyId.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalPolicyId.setDescription("An index identifying the Load Balancing Policy.")


class _DocsLoadBalPolicyRuleId_Type(Unsigned32):
    """Custom type docsLoadBalPolicyRuleId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_DocsLoadBalPolicyRuleId_Type.__name__ = "Unsigned32"
_DocsLoadBalPolicyRuleId_Object = MibTableColumn
docsLoadBalPolicyRuleId = _DocsLoadBalPolicyRuleId_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 4, 1, 1, 2),
    _DocsLoadBalPolicyRuleId_Type()
)
docsLoadBalPolicyRuleId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsLoadBalPolicyRuleId.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalPolicyRuleId.setDescription("An index for the rules entries associated within a policy.")


class _DocsLoadBalPolicyRulePtr_Type(RowPointer):
    """Custom type docsLoadBalPolicyRulePtr based on RowPointer"""
    defaultValue = (0, 0)


_DocsLoadBalPolicyRulePtr_Type.__name__ = "RowPointer"
_DocsLoadBalPolicyRulePtr_Object = MibTableColumn
docsLoadBalPolicyRulePtr = _DocsLoadBalPolicyRulePtr_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 4, 1, 1, 3),
    _DocsLoadBalPolicyRulePtr_Type()
)
docsLoadBalPolicyRulePtr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsLoadBalPolicyRulePtr.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalPolicyRulePtr.setDescription("A pointer to an entry in a rule table. E.g., docsLoadBalBasicRuleEnable in docsLoadBalBasicRuleEntry. A value pointing to zeroDotZero, an inactive Row or a non-existing entry is treated as no rule defined for this policy entry.")
_DocsLoadBalPolicyRowStatus_Type = RowStatus
_DocsLoadBalPolicyRowStatus_Object = MibTableColumn
docsLoadBalPolicyRowStatus = _DocsLoadBalPolicyRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 4, 1, 1, 5),
    _DocsLoadBalPolicyRowStatus_Type()
)
docsLoadBalPolicyRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsLoadBalPolicyRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalPolicyRowStatus.setDescription("The status of this conceptual row. There is no restriction on settings columns in this table when the value of docsLoadBalPolicyRowStatus is active(1). Setting this object to 'destroy' or 'notInService' for a row entry that is being referenced by docsLoadBalGrpDefaultPolicy in docsLoadBalGrpEntry returns an error code inconsistentValue.")
_DocsLoadBalBasicRuleTable_Object = MibTable
docsLoadBalBasicRuleTable = _DocsLoadBalBasicRuleTable_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 4, 2)
)
if mibBuilder.loadTexts:
    docsLoadBalBasicRuleTable.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalBasicRuleTable.setDescription("DOCSIS defined basic ruleset for load Balancing Policy. This table enables of disable load balancing for the groups pointing to this ruleset in the policy group.")
_DocsLoadBalBasicRuleEntry_Object = MibTableRow
docsLoadBalBasicRuleEntry = _DocsLoadBalBasicRuleEntry_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 4, 2, 1)
)
docsLoadBalBasicRuleEntry.setIndexNames(
    (0, "DOCS-LOADBALANCING-MIB", "docsLoadBalBasicRuleId"),
)
if mibBuilder.loadTexts:
    docsLoadBalBasicRuleEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalBasicRuleEntry.setDescription("An entry of DOCSIS defined basic ruleset. The object docsLoadBalBasicRuleEnable is used for instantiating an entry in this table via a RowPointer. Entries in this table persist after CMTS initialization.")


class _DocsLoadBalBasicRuleId_Type(Unsigned32):
    """Custom type docsLoadBalBasicRuleId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_DocsLoadBalBasicRuleId_Type.__name__ = "Unsigned32"
_DocsLoadBalBasicRuleId_Object = MibTableColumn
docsLoadBalBasicRuleId = _DocsLoadBalBasicRuleId_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 4, 2, 1, 1),
    _DocsLoadBalBasicRuleId_Type()
)
docsLoadBalBasicRuleId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsLoadBalBasicRuleId.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalBasicRuleId.setDescription("The unique index for this row.")


class _DocsLoadBalBasicRuleEnable_Type(Integer32):
    """Custom type docsLoadBalBasicRuleEnable based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("enabled", 1),
          ("disabled", 2),
          ("disabledPeriod", 3))
    )


_DocsLoadBalBasicRuleEnable_Type.__name__ = "Integer32"
_DocsLoadBalBasicRuleEnable_Object = MibTableColumn
docsLoadBalBasicRuleEnable = _DocsLoadBalBasicRuleEnable_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 4, 2, 1, 2),
    _DocsLoadBalBasicRuleEnable_Type()
)
docsLoadBalBasicRuleEnable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsLoadBalBasicRuleEnable.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalBasicRuleEnable.setDescription("When using this ruleset, load balancing is enabled or disabled by the values enabled(1) and disabled(2) respectively. Additionally, a Load Balancing disabling period is defined in docsLoadBalBasicRuleDisStart and docsLoadBalBasicRuleDisPeriod if this object value is set to disabledPeriod(3).")


class _DocsLoadBalBasicRuleDisStart_Type(Unsigned32):
    """Custom type docsLoadBalBasicRuleDisStart based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 86400),
    )


_DocsLoadBalBasicRuleDisStart_Type.__name__ = "Unsigned32"
_DocsLoadBalBasicRuleDisStart_Object = MibTableColumn
docsLoadBalBasicRuleDisStart = _DocsLoadBalBasicRuleDisStart_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 4, 2, 1, 3),
    _DocsLoadBalBasicRuleDisStart_Type()
)
docsLoadBalBasicRuleDisStart.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsLoadBalBasicRuleDisStart.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalBasicRuleDisStart.setUnits("seconds")
if mibBuilder.loadTexts:
    docsLoadBalBasicRuleDisStart.setDescription("if object docsLoadBalBasicRuleEnable is disablePeriod(3) Load Balancing is disabled starting at this object value time (seconds from 12 AM). Otherwise, this object has no meaning.")


class _DocsLoadBalBasicRuleDisPeriod_Type(Unsigned32):
    """Custom type docsLoadBalBasicRuleDisPeriod based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 86400),
    )


_DocsLoadBalBasicRuleDisPeriod_Type.__name__ = "Unsigned32"
_DocsLoadBalBasicRuleDisPeriod_Object = MibTableColumn
docsLoadBalBasicRuleDisPeriod = _DocsLoadBalBasicRuleDisPeriod_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 4, 2, 1, 4),
    _DocsLoadBalBasicRuleDisPeriod_Type()
)
docsLoadBalBasicRuleDisPeriod.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsLoadBalBasicRuleDisPeriod.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalBasicRuleDisPeriod.setUnits("seconds")
if mibBuilder.loadTexts:
    docsLoadBalBasicRuleDisPeriod.setDescription("If object docsLoadBalBasicRuleEnable is disablePeriod(3) Load Balancing is disabled for the period of time defined between docsLoadBalBasicRuleDisStart and docsLoadBalBasicRuleDisStart plus the period of time of docsLoadBalBasicRuleDisPeriod. Otherwise, this object value has no meaning.")
_DocsLoadBalBasicRuleRowStatus_Type = RowStatus
_DocsLoadBalBasicRuleRowStatus_Object = MibTableColumn
docsLoadBalBasicRuleRowStatus = _DocsLoadBalBasicRuleRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 1, 4, 2, 1, 5),
    _DocsLoadBalBasicRuleRowStatus_Type()
)
docsLoadBalBasicRuleRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsLoadBalBasicRuleRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalBasicRuleRowStatus.setDescription("This object is to create or delete rows in this table. There is no restriction for changing this row status or object's values in this table at any time.")
_DocsLoadBalConformance_ObjectIdentity = ObjectIdentity
docsLoadBalConformance = _DocsLoadBalConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 2)
)
_DocsLoadBalCompliances_ObjectIdentity = ObjectIdentity
docsLoadBalCompliances = _DocsLoadBalCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 2, 1)
)
_DocsLoadBalGroups_ObjectIdentity = ObjectIdentity
docsLoadBalGroups = _DocsLoadBalGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 2, 2)
)
docsIfCmtsCmStatusEntry.registerAugmentions(
    ("DOCS-LOADBALANCING-MIB",
     "docsLoadBalCmtsCmStatusEntry")
)
docsLoadBalCmtsCmStatusEntry.setIndexNames(*docsIfCmtsCmStatusEntry.getIndexNames())

# Managed Objects groups

docsLoadBalSystemGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 2, 2, 1)
)
docsLoadBalSystemGroup.setObjects(
      *(("DOCS-LOADBALANCING-MIB", "docsLoadBalEnable"),
        ("DOCS-LOADBALANCING-MIB", "docsLoadBalChgOverMacAddress"),
        ("DOCS-LOADBALANCING-MIB", "docsLoadBalChgOverDownFrequency"),
        ("DOCS-LOADBALANCING-MIB", "docsLoadBalChgOverUpChannelId"),
        ("DOCS-LOADBALANCING-MIB", "docsLoadBalChgOverInitTech"),
        ("DOCS-LOADBALANCING-MIB", "docsLoadBalChgOverCmd"),
        ("DOCS-LOADBALANCING-MIB", "docsLoadBalChgOverCommit"),
        ("DOCS-LOADBALANCING-MIB", "docsLoadBalChgOverLastCommit"),
        ("DOCS-LOADBALANCING-MIB", "docsLoadBalChgOverStatusMacAddr"),
        ("DOCS-LOADBALANCING-MIB", "docsLoadBalChgOverStatusDownFreq"),
        ("DOCS-LOADBALANCING-MIB", "docsLoadBalChgOverStatusUpChnId"),
        ("DOCS-LOADBALANCING-MIB", "docsLoadBalChgOverStatusInitTech"),
        ("DOCS-LOADBALANCING-MIB", "docsLoadBalChgOverStatusCmd"),
        ("DOCS-LOADBALANCING-MIB", "docsLoadBalChgOverStatusValue"),
        ("DOCS-LOADBALANCING-MIB", "docsLoadBalChgOverStatusUpdate"))
)
if mibBuilder.loadTexts:
    docsLoadBalSystemGroup.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalSystemGroup.setDescription("A collection of objects providing system-wide parameters for load balancing.")

docsLoadBalParametersGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 2, 2, 2)
)
docsLoadBalParametersGroup.setObjects(
      *(("DOCS-LOADBALANCING-MIB", "docsLoadBalGrpIsRestricted"),
        ("DOCS-LOADBALANCING-MIB", "docsLoadBalGrpInitTech"),
        ("DOCS-LOADBALANCING-MIB", "docsLoadBalGrpDefaultPolicy"),
        ("DOCS-LOADBALANCING-MIB", "docsLoadBalGrpEnable"),
        ("DOCS-LOADBALANCING-MIB", "docsLoadBalGrpChgOverSuccess"),
        ("DOCS-LOADBALANCING-MIB", "docsLoadBalGrpChgOverFails"),
        ("DOCS-LOADBALANCING-MIB", "docsLoadBalGrpStatus"),
        ("DOCS-LOADBALANCING-MIB", "docsLoadBalChannelStatus"),
        ("DOCS-LOADBALANCING-MIB", "docsLoadBalChnPairsOperStatus"),
        ("DOCS-LOADBALANCING-MIB", "docsLoadBalChnPairsInitTech"),
        ("DOCS-LOADBALANCING-MIB", "docsLoadBalChnPairsRowStatus"),
        ("DOCS-LOADBALANCING-MIB", "docsLoadBalRestrictCmMACAddr"),
        ("DOCS-LOADBALANCING-MIB", "docsLoadBalRestrictCmMacAddrMask"),
        ("DOCS-LOADBALANCING-MIB", "docsLoadBalRestrictCmStatus"))
)
if mibBuilder.loadTexts:
    docsLoadBalParametersGroup.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalParametersGroup.setDescription("A collection of objects containing the load balancing parameters.")

docsLoadBalPoliciesGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 2, 2, 3)
)
docsLoadBalPoliciesGroup.setObjects(
      *(("DOCS-LOADBALANCING-MIB", "docsLoadBalPolicyRulePtr"),
        ("DOCS-LOADBALANCING-MIB", "docsLoadBalPolicyRowStatus"))
)
if mibBuilder.loadTexts:
    docsLoadBalPoliciesGroup.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalPoliciesGroup.setDescription("A collection of objects providing policies.")

docsLoadBalBasicRuleGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 2, 2, 4)
)
docsLoadBalBasicRuleGroup.setObjects(
      *(("DOCS-LOADBALANCING-MIB", "docsLoadBalBasicRuleEnable"),
        ("DOCS-LOADBALANCING-MIB", "docsLoadBalBasicRuleDisStart"),
        ("DOCS-LOADBALANCING-MIB", "docsLoadBalBasicRuleDisPeriod"),
        ("DOCS-LOADBALANCING-MIB", "docsLoadBalBasicRuleRowStatus"))
)
if mibBuilder.loadTexts:
    docsLoadBalBasicRuleGroup.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalBasicRuleGroup.setDescription("DOCSIS defined basic Ruleset for load balancing policies.")

docsLoadBalCmtsCmStatusGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 2, 2, 5)
)
docsLoadBalCmtsCmStatusGroup.setObjects(
      *(("DOCS-LOADBALANCING-MIB", "docsLoadBalCmtsCmStatusGroupId"),
        ("DOCS-LOADBALANCING-MIB", "docsLoadBalCmtsCmStatusPolicyId"),
        ("DOCS-LOADBALANCING-MIB", "docsLoadBalCmtsCmStatusPriority"))
)
if mibBuilder.loadTexts:
    docsLoadBalCmtsCmStatusGroup.setStatus("current")
if mibBuilder.loadTexts:
    docsLoadBalCmtsCmStatusGroup.setDescription("Cable mode status extension objects.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

docsLoadBalBasicCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2, 2, 1, 1)
)
docsLoadBalBasicCompliance.setObjects(
      *(("DOCS-LOADBALANCING-MIB", "docsLoadBalSystemGroup"),
        ("DOCS-LOADBALANCING-MIB", "docsLoadBalParametersGroup"),
        ("DOCS-LOADBALANCING-MIB", "docsLoadBalPoliciesGroup"),
        ("DOCS-LOADBALANCING-MIB", "docsLoadBalBasicRuleGroup"),
        ("DOCS-LOADBALANCING-MIB", "docsLoadBalCmtsCmStatusGroup"))
)
if mibBuilder.loadTexts:
    docsLoadBalBasicCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    docsLoadBalBasicCompliance.setDescription("The compliance statement for DOCSIS load balancing systems.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "DOCS-LOADBALANCING-MIB",
    **{"ChannelChgInitTechMap": ChannelChgInitTechMap,
       "docsLoadBalanceMib": docsLoadBalanceMib,
       "docsLoadBalNotifications": docsLoadBalNotifications,
       "docsLoadBalMibObjects": docsLoadBalMibObjects,
       "docsLoadBalSystem": docsLoadBalSystem,
       "docsLoadBalEnable": docsLoadBalEnable,
       "docsLoadBalCmtsCmStatusTable": docsLoadBalCmtsCmStatusTable,
       "docsLoadBalCmtsCmStatusEntry": docsLoadBalCmtsCmStatusEntry,
       "docsLoadBalCmtsCmStatusGroupId": docsLoadBalCmtsCmStatusGroupId,
       "docsLoadBalCmtsCmStatusPolicyId": docsLoadBalCmtsCmStatusPolicyId,
       "docsLoadBalCmtsCmStatusPriority": docsLoadBalCmtsCmStatusPriority,
       "docsLoadBalChgOverObjects": docsLoadBalChgOverObjects,
       "docsLoadBalChgOverGroup": docsLoadBalChgOverGroup,
       "docsLoadBalChgOverMacAddress": docsLoadBalChgOverMacAddress,
       "docsLoadBalChgOverDownFrequency": docsLoadBalChgOverDownFrequency,
       "docsLoadBalChgOverUpChannelId": docsLoadBalChgOverUpChannelId,
       "docsLoadBalChgOverInitTech": docsLoadBalChgOverInitTech,
       "docsLoadBalChgOverCmd": docsLoadBalChgOverCmd,
       "docsLoadBalChgOverCommit": docsLoadBalChgOverCommit,
       "docsLoadBalChgOverLastCommit": docsLoadBalChgOverLastCommit,
       "docsLoadBalChgOverStatusTable": docsLoadBalChgOverStatusTable,
       "docsLoadBalChgOverStatusEntry": docsLoadBalChgOverStatusEntry,
       "docsLoadBalChgOverStatusMacAddr": docsLoadBalChgOverStatusMacAddr,
       "docsLoadBalChgOverStatusDownFreq": docsLoadBalChgOverStatusDownFreq,
       "docsLoadBalChgOverStatusUpChnId": docsLoadBalChgOverStatusUpChnId,
       "docsLoadBalChgOverStatusInitTech": docsLoadBalChgOverStatusInitTech,
       "docsLoadBalChgOverStatusCmd": docsLoadBalChgOverStatusCmd,
       "docsLoadBalChgOverStatusValue": docsLoadBalChgOverStatusValue,
       "docsLoadBalChgOverStatusUpdate": docsLoadBalChgOverStatusUpdate,
       "docsLoadBalGrpObjects": docsLoadBalGrpObjects,
       "docsLoadBalGrpTable": docsLoadBalGrpTable,
       "docsLoadBalGrpEntry": docsLoadBalGrpEntry,
       "docsLoadBalGrpId": docsLoadBalGrpId,
       "docsLoadBalGrpIsRestricted": docsLoadBalGrpIsRestricted,
       "docsLoadBalGrpInitTech": docsLoadBalGrpInitTech,
       "docsLoadBalGrpDefaultPolicy": docsLoadBalGrpDefaultPolicy,
       "docsLoadBalGrpEnable": docsLoadBalGrpEnable,
       "docsLoadBalGrpChgOverSuccess": docsLoadBalGrpChgOverSuccess,
       "docsLoadBalGrpChgOverFails": docsLoadBalGrpChgOverFails,
       "docsLoadBalGrpStatus": docsLoadBalGrpStatus,
       "docsLoadBalChannelTable": docsLoadBalChannelTable,
       "docsLoadBalChannelEntry": docsLoadBalChannelEntry,
       "docsLoadBalChannelIfIndex": docsLoadBalChannelIfIndex,
       "docsLoadBalChannelStatus": docsLoadBalChannelStatus,
       "docsLoadBalChnPairsTable": docsLoadBalChnPairsTable,
       "docsLoadBalChnPairsEntry": docsLoadBalChnPairsEntry,
       "docsLoadBalChnPairsIfIndexDepart": docsLoadBalChnPairsIfIndexDepart,
       "docsLoadBalChnPairsIfIndexArrive": docsLoadBalChnPairsIfIndexArrive,
       "docsLoadBalChnPairsOperStatus": docsLoadBalChnPairsOperStatus,
       "docsLoadBalChnPairsInitTech": docsLoadBalChnPairsInitTech,
       "docsLoadBalChnPairsRowStatus": docsLoadBalChnPairsRowStatus,
       "docsLoadBalRestrictCmTable": docsLoadBalRestrictCmTable,
       "docsLoadBalRestrictCmEntry": docsLoadBalRestrictCmEntry,
       "docsLoadBalRestrictCmIndex": docsLoadBalRestrictCmIndex,
       "docsLoadBalRestrictCmMACAddr": docsLoadBalRestrictCmMACAddr,
       "docsLoadBalRestrictCmMacAddrMask": docsLoadBalRestrictCmMacAddrMask,
       "docsLoadBalRestrictCmStatus": docsLoadBalRestrictCmStatus,
       "docsLoadBalPolicyObjects": docsLoadBalPolicyObjects,
       "docsLoadBalPolicyTable": docsLoadBalPolicyTable,
       "docsLoadBalPolicyEntry": docsLoadBalPolicyEntry,
       "docsLoadBalPolicyId": docsLoadBalPolicyId,
       "docsLoadBalPolicyRuleId": docsLoadBalPolicyRuleId,
       "docsLoadBalPolicyRulePtr": docsLoadBalPolicyRulePtr,
       "docsLoadBalPolicyRowStatus": docsLoadBalPolicyRowStatus,
       "docsLoadBalBasicRuleTable": docsLoadBalBasicRuleTable,
       "docsLoadBalBasicRuleEntry": docsLoadBalBasicRuleEntry,
       "docsLoadBalBasicRuleId": docsLoadBalBasicRuleId,
       "docsLoadBalBasicRuleEnable": docsLoadBalBasicRuleEnable,
       "docsLoadBalBasicRuleDisStart": docsLoadBalBasicRuleDisStart,
       "docsLoadBalBasicRuleDisPeriod": docsLoadBalBasicRuleDisPeriod,
       "docsLoadBalBasicRuleRowStatus": docsLoadBalBasicRuleRowStatus,
       "docsLoadBalConformance": docsLoadBalConformance,
       "docsLoadBalCompliances": docsLoadBalCompliances,
       "docsLoadBalBasicCompliance": docsLoadBalBasicCompliance,
       "docsLoadBalGroups": docsLoadBalGroups,
       "docsLoadBalSystemGroup": docsLoadBalSystemGroup,
       "docsLoadBalParametersGroup": docsLoadBalParametersGroup,
       "docsLoadBalPoliciesGroup": docsLoadBalPoliciesGroup,
       "docsLoadBalBasicRuleGroup": docsLoadBalBasicRuleGroup,
       "docsLoadBalCmtsCmStatusGroup": docsLoadBalCmtsCmStatusGroup}
)
